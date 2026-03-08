# header.py

from tkinter import *

class EnterButton(Button) :
	def __init__(self, master = None, **kwargs) :
		super().__init__(master, **kwargs)
		self.bind("<Return>", self._on_enter)
		self.config(takefocus = True)
	
	def _on_enter(self, event) :
		if str(self.cget("state")) != "disabled" :
			self.invoke()
		return "break"

class EnterEntry(Entry) :
	def __init__(self, master = None, **kwargs) :
		super().__init__(master, **kwargs)
		self._enter_target = None
		self._enter_invoke = None
		
		self._shift_enter_target = None
		self._shift_enter_invoke = None
		
		self.bind("<Return>", self._on_enter)
		self.bind("<Shift-Return>", self._on_shift_enter)
		self.config(takefocus = True)
	
	def set_enter_target(self, widget) :
		self._enter_target = widget
		self._enter_invoke = None
		return self
	
	def set_enter_invoke(self, button) :
		self._enter_target = None
		self._enter_invoke = button
		return self
	
	def set_shift_enter_target(self, widget) :
		self._shift_enter_target = widget
		self._shift_enter_invoke = None
		return self
	
	def set_shift_enter_invoke(self, button) :
		self._shift_enter_target = None
		self._shift_enter_invoke = button
		return self
	
	def clear_enter_action(self) :
		self._enter_target = None
		self._enter_invoke = None
		return self
	
	def clear_shift_enter_action(self) :
		self._shift_enter_target = None
		self._shift_enter_invoke = None
		return self
	
	def _on_shift_enter(self, event) :
		if self._shift_enter_invoke != None :
			try :
				if str(self._shift_enter_invoke.cget("state")) != "disabled" :
					self._shift_enter_invoke.invoke()
			except :
				pass
			return "break"
		
		if self._shift_enter_target != None :
			try :
				self._shift_enter_target.focus_set()
			except :
				pass
			return "break"
		
		return "break"
	
	def _on_enter(self, event) :
		if self._enter_invoke != None :
			try :
				if str(self._enter_invoke.cget("state")) != "disabled" :
					self._enter_invoke.invoke()
			except :
				pass
			return "break"
		
		if self._enter_target != None :
			try :
				self._enter_target.focus_set()
			except :
				pass
			return "break"
		
		return None

class Page(Frame) :
	def __init__(self, parent, on_prev = None, on_next = None) :
		super().__init__(parent)

		self.grid_rowconfigure(0, weight = 1)
		self.grid_columnconfigure(0, weight = 1)

		self.content = Frame(self)
		self.content.grid(row = 0, column = 0, sticky = "nsew")

		nav = Frame(self)
		nav.grid(row = 1, column = 0, sticky = "ew", padx = 20, pady = 20)
		nav.grid_columnconfigure(0, weight = 1)

		buttons = Frame(nav)
		buttons.grid(row = 0, column = 0, sticky = "e")

		self.prev_btn = EnterButton(buttons, text = "이전", width = 12)
		self.next_btn = EnterButton(buttons, text = "다음", width = 12)

		self.prev_btn.pack(side = "left", padx = (0, 10))
		self.next_btn.pack(side = "left")

		self.set_prev(on_prev)
		self.set_next(on_next)

	def set_prev(self, cb) :
		if cb == None :
			self.prev_btn.config(command = lambda : None, state = DISABLED)
		else :
			self.prev_btn.config(command = cb, state = NORMAL)

	def set_next(self, cb) :
		if cb == None :
			self.next_btn.config(command = lambda : None, state = DISABLED)
		else :
			self.next_btn.config(command = cb, state = NORMAL)
	
	def _collect_enter_entries(self, root_widget) :
		out = []
		stack = [root_widget]
		while stack :
			w = stack.pop()
			if isinstance(w, EnterEntry) :
				out.append(w)
			
			try :
				children = w.winfo_children()
			except :
				children = []
			stack.extend(reversed(children))
		return out
	
	def wire_enter_entries_linear(self, last_target = None, invoke_last = False) :
		entries = self._collect_enter_entries(self.content)
		if not entries :
			return
		
		for i in range(len(entries) - 1) :
			entries[i].set_enter_target(entries[i + 1])
		
		target = last_target if last_target != None else self.next_btn
		
		if invoke_last :
			entries[-1].set_enter_invoke(target)
		else :
			entries[-1].set_enter_target(target)
	
	def focus_default(self) :
		entries = self._collect_enter_entries(self.content)
		if entries :
			entries[0].focus_set()
		else :
			self.next_btn.focus_set()

class PageStack(Frame) :
	def __init__(self, parent, n_pages = 1) :
		super().__init__(parent)
		if n_pages < 1 :
			raise ValueError("n_pages must be >= 1")

		self.grid_rowconfigure(0, weight = 1)
		self.grid_columnconfigure(0, weight = 1)
		
		self.pages = []
		
		self.prev_action = [None] * n_pages
		self.next_action = [None] * n_pages
		
		self.prev_text = [None] * n_pages
		self.next_text = [None] * n_pages
		
		self.lock_prev = [False] * n_pages
		self.lock_next = [False] * n_pages
		
		self.idx = 0

		for _ in range(n_pages) :
			self._create_one_page()
		
		self.show(0)
    
	@property
	def n(self) :
		return len(self.pages)

	def add_pages(self, k : int) :
		if k <= 0 :
			return
		for _ in range(k) :
			self._create_one_page()
			self.prev_action.append(None)
			self.next_action.append(None)
			self.prev_text.append(None)
			self.next_text.append(None)
			self.lock_prev.append(False)
			self.lock_next.append(False)
		self._wire_buttons()

	def show(self, i : int) :
		self.idx = i
		self.pages[i].tkraise()
		self._wire_buttons()
		
		self.pages[i].focus_default()
	
	def set_prev(self, i, func = None, text = None, enabled = True) :
		self.prev_action[i] = func
		self.prev_text[i] = text
		
		if not enabled :
			self.prev_action[i] = lambda : None
			self.lock_prev[i] = True
		if self.idx == i :
			self._wire_buttons()
	
	def set_next(self, i, func = None, text = None, enabled = True) :
		self.next_action[i] = func
		self.next_text[i] = text
		
		if not enabled :
			self.next_action[i] = lambda : None
			self.lock_next[i] = True
		if self.idx == i :
			self._wire_buttons()
	
	def reset_prev(self, i) :
		self.prev_action[i] = None
		self.prev_text[i] = None
		if self.idx == i :
			self._wire_buttons()
	
	def reset_next(self, i) :
		self.next_action[i] = None
		self.next_text[i] = None
		if self.idx == i :
			self._wire_buttons()
	
	
	def _create_one_page(self) :
		p = Page(self)
		p.grid(row = 0, column = 0, sticky = "nsew")
		self.pages.append(p)
		return p

	def _finish(self) :
		self.winfo_toplevel().destroy()

	def _wire_buttons(self) :
		i = self.idx
		p = self.pages[i]
		
		if i == 0 or self.lock_prev[i] :
			default_prev_act = None
		else :
			default_prev_act = lambda : self.show(i - 1)
		
		prev_act = self.prev_action[i] if self.prev_action[i] != None else default_prev_act
		prev_txt = self.prev_text[i] if self.prev_text[i] != None else "이전"
		
		p.prev_btn.config(text = prev_txt)
		p.set_prev(prev_act)

		if i == self.n - 1 :
			default_next_act = self._finish
			default_next_txt = "종료"
		else :
			default_next_act = (lambda : self.show(i + 1) if not self.lock_next[i] else None)
			default_next_txt = "다음"
		
		next_act = self.next_action[i] if self.next_action[i] != None else default_next_act
		next_txt = self.next_text[i] if self.next_text[i] != None else default_next_txt
		
		p.next_btn.config(text = next_txt)
		p.set_next(next_act)

class SlotListFrame(Frame) :
	def __init__(self, parent, *, min_count = 0, max_count = 999, slot_padx = 0, slot_pady = 6) :
		super().__init__(parent)
		self.min_count = min_count
		self.max_count = max_count
		self.slot_padx = slot_padx
		self.slot_pady = slot_pady
		
		self.slots : list[Frame] = []
		
		self.body = Frame(self)
		self.body.pack(fill = "both", expand = True)
		
		self.set_count(min_count)
	
	@property
	def count(self) -> int :
		return len(self.slots)
	
	def add_one(self) -> Frame :
		if self.count >= self.max_count :
			return self.slots[-1] if self.slots else None
		
		slot = Frame(self.body)
		slot.pack(fill = "x", padx = self.slot_padx, pady = self.slot_pady, anchor = "w")
		self.slots.append(slot)
		return slot
	
	def remove_one(self) :
		if self.count <= self.min_count :
			return
		
		self.slots.pop().destroy()
	
	def set_count(self, n : int) :
		n = max(self.min_count, min(self.max_count, n))
		while self.count < n :
			self.add_one()
		while self.count > n :
			self.remove_one()
	
	def clear_slot(self, i : int) :
		for w in self.slots[i].winfo_children() :
			w.destroy()
	
	def clear_all_slots(self) :
		for i in range(self.count) :
			self.clear_slot(i)

class ScrollableFrame(Frame) :
	def __init__(self, parent, *, yscroll = True) :
		super().__init__(parent)
		
		self.canvas = Canvas(self, highlightthickness = 0)
		self.canvas.pack(side = "left", fill = "both", expand = True)
		
		self.vsb = None
		if yscroll :
			self.vsb = Scrollbar(self, orient = "vertical", command = self.canvas.yview)
			self.vsb.pack(side = "right", fill = "y")
			self.canvas.configure(yscrollcommand= self.vsb.set)
		
		self.content = Frame(self.canvas)
		self._win_id = self.canvas.create_window((0, 0), window = self.content, anchor = "nw")
		
		self.content.bind("<Configure>", self._on_content_configure)
		self.canvas.bind("<Configure>", self._on_canvas_configure)
		
		self._bind_mousewheel(self.canvas)
		self._bind_mousewheel(self.content)
	
	def refresh(self) :
		self.update_idletasks()
		self.canvas.configure(scrollregion = self.canvas.bbox("all"))
	
	def scroll_to_top(self) :
		self.refresh()
		self.canvas.yview_moveto(0)
	
	def _on_content_configure(self, event) :
		self.canvas.configure(scrollregion = self.canvas.bbox("all"))
	
	def _on_canvas_configure(self, event) :
		self.canvas.itemconfigure(self._win_id, width = event.width)
	
	def _on_mousewheel(self, event) :
		if self.vsb != None :
			self.canvas.yview_scroll(int(-event.delta / 120), "units")
		return "break"
	
	def _bind_mousewheel(self, widget) :
		widget.bind("<Enter>", lambda e : widget.bind_all("<MouseWheel>", self._on_mousewheel))
		widget.bind("<Leave>", lambda e : widget.unbind_all("<MouseWheel>"))

def ensure(parent_dict : dict, key : str, factory) :
	if key not in parent_dict :
		parent_dict[key] = factory()
	return parent_dict[key]

def show_only(frames : dict, name : str, pack_kwargs = None) :
	for k, f in frames.items() :
		try :
			f.pack_forget()
		except :
			pass
	
	f = frames[name]
	if pack_kwargs == None :
		pack_kwargs = {"fill" : "both", "expand" : True}
	f.pack(**pack_kwargs)

def bind_text_next(text_widget, button):
	def _on_ctrl_enter(event):
		if str(button.cget("state")) != "disabled":
			button.invoke()
		return "break"
	text_widget.bind("<Control-Return>", _on_ctrl_enter)
	text_widget.bind("<Control-KP_Enter>", _on_ctrl_enter)

def get_text_lines(text_widget):
	s = text_widget.get("1.0", "end-1c")
	return s.splitlines()

def clear_frame(frame):
    for w in frame.winfo_children():
        try:
            w.destroy()
        except:
            pass


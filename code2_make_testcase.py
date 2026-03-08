# code2_make_testcase.py

import subprocess, os
from tkinter import *
from header import *
from tkinter import messagebox

headerFont = ("맑은 고딕", 20)
contentFont = ("맑은 고딕", 12)

def maketest() :
	
	root = Tk()
	root.title("Make Testcase")
	root.geometry("900x600")
	root.resizable(False, False)
	
	pageStack = PageStack(root, n_pages = 8)
	
	pageStack.pack(fill = "both", expand = True)
	
	def Page_0_0() :
		pass
	def Page_1_0() :
		pass
	def Page_1_1() :
		pass
	def Page_1_2() :
		pass
	def Page_1_3() :
		pass
	def Page_2_0() :
		pass
	def Page_3_0() :
		pass
	def Page_3_1() :
		pass
	def Page_4_0() :
		pass
	def Page_5_0() :
		pass
	def Page_6_0() :
		pass
	def Page_7_0() :
		pass
	
	ui = {}
	
	srcdir = "src"
	subdir = ""
	maindir = ""
	
	program = ""
	textfile = ""
	
	program_contents = ""
		
	filename_prefix, filename_suffix = "", ""
	
	Mode = 0
	_prev_Mode = None
	_mode_change = False
	total_score = 0
	use_comment = 0
	
	groups = []
	wizard = {"stage" : "group", "g" : 0, "t" : 0}
	
	def Page_0_0() :
		p0_page = pageStack.pages[0]
		p0 = p0_page.content
		
		if 0 not in ui :
			ui[0] = {}
		
		frames = ensure(ui[0], "frames", lambda : {})
		intro = ensure(frames, "intro", lambda : Frame(p0))
		fname = ensure(frames, "filename", lambda : Frame(p0))
		
		def show_intro() :
			show_only(frames, "intro")
			
			try:
				p0_page.next_btn.config(state = DISABLED)
			except:
				pass
			
			try:
				pageStack.lock_next[0] = True
			except:
				pass
			
			try :
				ui[0]["start_btn"].focus_set()
			except :
				pass
			
			pageStack.show(0)
			
			try :
				p0_page.set_next(None)
				p0_page.next_btn.config(text = "다음")
			except :
				pass
		
		def show_filename() :
			show_only(frames, "filename")
			
			try:
				p0_page.next_btn.config(state = NORMAL)
			except:
				pass
			
			try:
				pageStack.lock_next[0] = False
			except:
				pass
			
			pageStack.set_next(0, func = Page_1_0)
			
			try :
				p0_page.wire_enter_entries_linear(last_target = p0_page.next_btn, invoke_last = True)
			except :
				pass
			
			try :
				ui[0]["grid_prefix_entry"].focus_set()
			except :
				pass
			
			pageStack.show(0)
		
		if not getattr(intro, "_inited", False) :
			intro._inited = True
			
			Label(
				intro,
				text = "[사용 방법]",
				width = 100,
				height = 1,
				fg = "blue",
				relief = "flat",
				font = headerFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			).pack()
			
			Label(
				intro,
				text = 
					"■ Enter\n"
					"- 다음 입력 칸으로 이동\n"
					"- 또는 '다음' 버튼과 동일 동작\n\n"
					"■ Shift + Enter\n"
					"- 입력 칸 추가(+)\n\n"
					"■ Ctrl + Enter\n"
					"- (테스트 케이스 입력 화면에서) 실행(run)\n"
					"- 실행 결과(stdout/stderr)를 확인하여 테스트 케이스 확정\n\n"
					"※ 실행하지 않은 테스트 케이스는 저장되지 않습니다.",
				width = 100,
				height = 16,
				fg = "black",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "nw",
				padx = 10,
				pady = 10
			).pack(fill = "both", expand = True)
			
			start_btn = ensure(ui[0], "start_btn", lambda : EnterButton(intro, text = "시작", width = 12))
			start_btn.config(command = show_filename)
			start_btn.pack(pady = 20)
		
		if not getattr(fname, "_inited", False) :
			fname._inited = True
			
			title = ensure(ui[0], "title", lambda : \
				Label(
					fname,
					text = "[파일명]",
					width = 100,
					height = 1,
					fg = "blue",
					relief = "flat",
					font = headerFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 10
				)
			)
			title.pack()
			
			content = ensure(ui[0], "content", lambda : \
				Label(
					fname,
					text = "채점할 과제의 접두사와 접미사를 입력하세요.",
					width = 100,
					height = 1,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 10
				)   
			)
			content.pack()
			
			grid = ensure(ui[0], "grid", lambda : Frame(fname))
			grid.pack(anchor = "w", padx = 20, pady = 20)
			
			ensure(ui[0], "grid_prefix_label", lambda : Label(grid, text = "접두사", font = contentFont)) \
				.grid(row = 0, column = 0, sticky = "e", padx = (0, 10), pady = 5)
			
			ensure(ui[0], "grid_prefix_entry", lambda : EnterEntry(grid, font = contentFont, width = 20)) \
				.grid(row = 0, column = 1, sticky = "w", pady = 5)
			
			ensure(ui[0], "grid_suffix_label", lambda : Label(grid, text = "접미사", font = contentFont)) \
				.grid(row = 1, column = 0, sticky = "e", padx = (0, 10), pady = 5)
			
			ensure(ui[0], "grid_suffix_entry", lambda : EnterEntry(grid, font = contentFont, width = 20)) \
				.grid(row = 1, column = 1, sticky = "w", pady = 5)
		
		show_intro()
	
	def Page_1_0() :
		nonlocal filename_prefix, filename_suffix, subdir, maindir, program, textfile, program_contents
		
		filename_prefix = ui[0]["grid_prefix_entry"].get()
		filename_suffix = ui[0]["grid_suffix_entry"].get()
				
		subdir = filename_prefix + "20xxxxxx" + filename_suffix
		maindir = os.path.join(srcdir, subdir)
		
		program = os.path.join(maindir, filename_prefix + "ans" + filename_suffix + ".py")
		textfile = os.path.join(maindir, filename_prefix + "testcase" + filename_suffix + ".txt")
		
		p1 = pageStack.pages[1].content
		
		
		if 1 not in ui :
			ui[1] = {}
		
		frames = ensure(ui[1], "frames", lambda : {})
		
		ensure(frames, "main", lambda : Frame(p1))
		ensure(frames, "subdirlost", lambda : Frame(p1))
		ensure(frames, "programlost", lambda : Frame(p1))
		
		b = os.path.exists(maindir)
		
		if b :
			Page_1_1()
		else :
			Page_1_2()
			return
		
		try :
			with open(program, "r", encoding = "utf-8") as f :
				program_contents = f.readlines()
		except :
			Page_1_3()
			return
		
		pageStack.show(1)
	
	def Page_1_1() :
		nonlocal Mode, subdir
		
		if 1 not in ui :
			ui[1] = {}
		
		frames = ui[1]["frames"]
		show_only(frames, "main")
		
		main = ensure(ui[1], "main", dict)
		root_frame = frames["main"]
		
		title = ensure(main, "title", lambda : \
			Label(
				root_frame,
				text = "[코드 첫 줄 수정]",
				width = 100,
				height = 1,
				fg = "blue",
				relief = "flat",
				font = headerFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		title.pack()
		
		content = ensure(main, "content", lambda : \
			Label(
				root_frame,
				width = 100,
				height = 3,
				fg = "black",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		content.pack()
		
		content.config(text = 
			f"{subdir}을 채점합니다.\n"
			"코드 첫 줄을 수정하여 변수 등의 처음 상태를 변경할 수 있습니다.\n"
			"코드의 첫 줄을 수정하시겠습니까?"
		)
		
		radio_frame = ensure(main, "radio_frame", lambda : Frame(root_frame))
		radio_frame.pack()
		
		mode = ensure(main, "mode", lambda : IntVar(value = 1))
		
		ensure(main, "radio_1", lambda : \
		 	Radiobutton(
				radio_frame,
				variable = mode,
				value = 1,
				text = "예",
				font = contentFont,
				width = 12
			)
		).pack(pady = 20)
		
		ensure(main, "radio_0", lambda : \
			Radiobutton(
				radio_frame,
				variable = mode,
				value = 0,
				text = "아니오",
				font = contentFont,
				width = 12
			)
		).pack(pady = 20)
		
		pageStack.lock_next[1] = True
		pageStack.set_next(1, func = Page_2_0)
	
	def Page_1_2() :
		if 1 not in ui :
			ui[1] = {}
		
		frames = ui[1]["frames"]
		show_only(frames, "subdirlost")
		
		box = ensure(ui[1], "subdirlost", dict)
		root_frame = frames["subdirlost"]
		
		label = ensure(box, "label", lambda : \
			Label(
				root_frame,
				width = 100,
				height = 2,
				fg = "red",
				relief = "flat",
				font = contentFont
			)
		)
		label.pack(pady = 20)
		
		label.config(text = 
			f"오류 : {srcdir}에 {subdir} 디렉토리가 존재하지 않습니다.\n"
			"classify를 다시 진행하거나, 올바른 접두사 및 접미사를 입력해 주세요."
		)
		
		pageStack.set_next(1, func = pageStack._finish, text = "종료")
		
		pageStack.show(1)
	
	def Page_1_3() :
		if 1 not in ui :
			ui[1] = {}
		
		frames = ui[1]["frames"]
		show_only(frames, "programlost")
		
		box = ensure(ui[1], "programlost", dict)
		root_frame = frames["programlost"]
		
		label = ensure(box, "label", lambda : \
			Label(
				root_frame,
				width = 100,
				height = 2,
				fg = "red",
				relief = "flat",
				font = contentFont
			)
		)
		label.pack(pady = 20)
		
		label.config(text = 
			(f"오류 : 정답 코드 {program}가 존재하지 않습니다.\n"
			f"{program} 파일을 현재 디렉토리로 옮긴 후 재시도해 주세요.")
		)
		
		ensure(box, "retry_button", lambda : EnterButton(root_frame, text = "재시도", command = Page_1_0, width = 12))\
			.pack(pady = 20)
		
		pageStack.show(1)
	
	def Page_2_0() :
		nonlocal Mode, subdir, _prev_Mode, _mode_change
		
		Mode = ui[1]["main"]["mode"].get()
		
		if _prev_Mode != None and Mode != _prev_Mode :
			_mode_change = True
		_prev_Mode = Mode
		
		p2_page = pageStack.pages[2]
		p2 = p2_page.content
		
		if 2 not in ui :
			ui[2] = {}
		
		title = ensure(ui[2], "title", lambda : \
			Label(
				p2,
				text = "[제한 키워드]",
				width = 100,
				height = 1,
				fg = "blue",
				relief = "flat",
				font = headerFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		title.pack()
		
		content = ensure(ui[2], "content", lambda : \
			Label(
				p2,
				text = ("제한 키워드는 발견 시 자동으로 0점 처리됩니다.\n"
						"제한할 키워드를 입력하세요.\n"
						"Shift + Enter 키를 눌러서 입력 칸을 추가할 수 있습니다.\n"
						"또는 키워드를 공백으로 구분해서 입력하세요."),
				width = 100,
				height = 4,
				fg = "black",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		content.pack()
		
		body = ensure(ui[2], "body", lambda : Frame(p2))
		body.pack(fill = "both", expand = True, padx = 20, pady = (0, 20))
		
		body.grid_rowconfigure(0, weight = 1)
		body.grid_columnconfigure(0, weight = 1)
		
		scroll = ensure(ui[2], "scroll", lambda : ScrollableFrame(ui[2]["body"]))
		scroll.grid(row = 0, column = 0, sticky = "nsew")
		
		buttons = ensure(ui[2], "buttons", lambda : Frame(ui[2]["body"]))
		buttons.grid(row = 0, column = 1, sticky = "ns", padx = (10, 0))
		
		plus_button = ensure(ui[2], "plus_button", lambda : EnterButton(ui[2]["buttons"], text = "+", width = 3))
		plus_button.pack(fill = "y", pady = (0, 10))
		
		minus_button = ensure(ui[2], "minus_button", lambda : EnterButton(ui[2]["buttons"], text = "-", width = 3))
		minus_button.pack(fill = "y")
		
		slots = ensure(ui[2], "slots", lambda : \
			SlotListFrame(
				ui[2]["scroll"].content,
				min_count = 1,
				max_count = 999,
				slot_padx = 0,
				slot_pady = 4
			)
		)
		slots.pack(fill = "both", expand = True)
		
		entries = ensure(ui[2], "entries", list)
		
		
		def rewire_entries() :
			p2_page.wire_enter_entries_linear(last_target = p2_page.next_btn, invoke_last = False)
			
			for e in entries :
				try :
					e.clear_shift_enter_action()
				except :
					pass
			
			if entries :
				entries[-1].set_shift_enter_invoke(plus_button)
		
		def make_entry(slot : Frame) -> EnterEntry :
			e = EnterEntry(slot, font = contentFont)
			e.pack(fill = "x", expand = True)
			return e
		
		def add_entry() :
			slot = slots.add_one()
			if slot == None :
				return
			e = make_entry(slot)
			entries.append(e)
			rewire_entries()
			e.focus_set()
		
		def remove_entry() :
			if slots.count <= slots.min_count :
				return
			slots.remove_one()
			e = entries.pop()
			try :
				e.destroy()
			except :
				pass
			rewire_entries()
			if entries :
				entries[-1].focus_set()
		
		plus_button.config(command = add_entry)
		minus_button.config(command = remove_entry)
		
		inited = ensure(ui[2], "_inited_entries", lambda : False)
		
		if not inited :
			ui[2]["_inited_entries"] = True
			
			for slot in slots.slots :
				entries.append(make_entry(slot))
		
		rewire_entries()
		
		pageStack.set_next(2, func = Page_3_0)
		
		pageStack.show(2)
	
	def Page_3_0() :
		p3_page = pageStack.pages[3]
		p3 = p3_page.content
		
		if 3 not in ui :
			ui[3] = {}
		
		title = ensure(ui[3], "title", lambda : \
			Label(
				p3,
				text = "[전체 점수]",
				width = 100,
				height = 1,
				fg = "blue",
				relief = "flat",
				font = headerFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		title.pack()
		
		content = ensure(ui[3], "content", lambda : \
			Label(
				p3,
				text = ("전체 점수를 입력하세요.\n"
						"추후 그룹별 점수의 합이 전체 점수와 같은지를 검사합니다."),
				width = 100,
				height = 2,
				fg = "black",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		content.pack()
		
		ensure(ui[3], "total_score_entry", lambda : EnterEntry(p3, font = contentFont, width = 10, justify = "center")).pack()
		
		ensure(ui[3], "error_label", lambda : \
			Label(
				p3,
				text = "",
				width = 100,
				height = 1,
				fg = "red",
				relief = "flat",
				font = contentFont
			)
		).pack()
		
		pageStack.set_next(3, func = Page_3_1)
		
		p3_page.wire_enter_entries_linear(last_target = p3_page.next_btn, invoke_last = True)
		pageStack.show(3)
	
	def Page_3_1() :
		nonlocal total_score
		
		ui[3]["error_label"].config(text = "")
		
		try :
			total_score = float(ui[3]["total_score_entry"].get())
			if total_score.is_integer() :
				total_score = int(total_score)
			Page_4_0()
		except :
			ui[3]["error_label"].config(text = f"입력값이 실수가 아닙니다. 실수를 입력해 주시기 바랍니다.")
	
	def Page_4_0() :
		if 4 not in ui :
			ui[4] = {}
		
		p4_page = pageStack.pages[4]
		p4 = p4_page.content
		
		title = ensure(ui[4], "title", lambda : \
			Label(
				p4,
				text = "[감점 코멘트 사용 여부]",
				width = 100,
				height = 1,
				fg = "blue",
				relief = "flat",
				font = headerFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		title.pack()
		
		content = ensure(ui[4], "content", lambda : \
			Label(
				p4,
				text = ("테스트 그룹마다 감점 코멘트를 설정할 수 있습니다.\n"
						"감점 코멘트는 채점 시 감점된 사항에 한해 엑셀에 추가될 때 사용됩니다.\n"
						"감점 코멘트를 설정하시겠습니까?"),
				width = 100,
				height = 3,
				fg = "black",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		content.pack()
		
		radio_frame = ensure(ui[4], "radio_frame", lambda : Frame(p4))
		radio_frame.pack()
		
		use_comment = ensure(ui[4], "use_comment", lambda : IntVar(value = 1))
		
		ensure(ui[4], "radio_1", lambda : \
		 	Radiobutton(
				radio_frame,
				variable = use_comment,
				value = 1,
				text = "예",
				font = contentFont,
				width = 12
			)
		).pack(pady = 20)
		
		ensure(ui[4], "radio_0", lambda : \
			Radiobutton(
				radio_frame,
				variable = use_comment,
				value = 0,
				text = "아니오",
				font = contentFont,
				width = 12
			)
		).pack(pady = 20)
		
		pageStack.set_next(4, func = Page_5_0)
		pageStack.show(4)
	
	def Page_5_0() :
		nonlocal use_comment
		
		use_comment = ui[4]["use_comment"].get()
		
		p5_page = pageStack.pages[5]
		p5 = p5_page.content
		
		if 5 not in ui :
			ui[5] = {}
		
		title = ensure(ui[5], "title", lambda : \
			Label(
				p5,
				text = "[그룹 설정]",
				width = 100,
				height = 1,
				fg = "blue",
				relief = "flat",
				font = headerFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		title.pack()
		
		content = ensure(ui[5], "content", lambda : \
			Label(
				p5,
				text = ("그룹의 이름과 점수를 입력하세요.\n"
						"채점할 코드가 같은 그룹에 속한 테스트 케이스를 모두 통과해야 점수가 부여됩니다.\n"
						"점수 총합이 총점과 같아야 합니다.\n"
						f"총점은 {total_score}점입니다."),
				width = 100,
				height = 4,
				fg = "black",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		content.pack()
		
		error_label = ensure(ui[5], "error_label", lambda : \
			Label(
				p5,
				text = "",
				width = 100,
				height = 4,
				fg = "red",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		error_label.pack(anchor = "w", padx = 10)
		
		body = ensure(ui[5], "body", lambda : Frame(p5))
		body.pack(fill = "both", expand = True, padx = 20, pady = (0, 20))
		body.grid_rowconfigure(1, weight = 1)
		body.grid_columnconfigure(0, weight = 1)
		
		table_head = ensure(ui[5], "table_head", lambda : Frame(body))
		table_head.grid(row = 0, column = 0, sticky = "ew", pady = (0, 6))
		
		table_head.grid_columnconfigure(0, weight = 3)
		table_head.grid_columnconfigure(1, weight = 1)
		table_head.grid_columnconfigure(2, weight = 4)
		
		scroll = ensure(ui[5], "scroll", lambda : ScrollableFrame(body))
		scroll.grid(row = 1, column = 0, sticky = "nsew")
		
		def sync_gutter() :
			ysb = None
			for name in ("ysb", "vsb", "vscroll", "scrollbar_y", "y_scrollbar") :
				if hasattr(scroll, name) :
					ysb = getattr(scroll, name)
					break
			
			if ysb == None :
				w = 20
			else :
				scroll.update_idletasks()
				w = ysb.winfo_width()
				if w <= 1 :
					w = 20
			
			try :
				table_head._gutter.config(width = w)
				table_head.grid_columnconfigure(3, minsize = w)
			except :
				pass
		
		buttons = ensure(ui[5], "buttons", lambda : Frame(body))
		buttons.grid(row = 1, column = 1, sticky = "nsew")
		
		plus_button = ensure(ui[5], "plus_button", lambda : EnterButton(buttons, text = "+", width = 3))
		plus_button.pack(fill = "y", pady = (0, 10))
		
		minus_button = ensure(ui[5], "minus_button", lambda : EnterButton(buttons, text = "-", width = 3))
		minus_button.pack(fill = "y")
		
		slots = ensure(ui[5], "slots", lambda : \
			SlotListFrame(
				scroll.content,
				min_count = 1,
				max_count = 999,
				slot_padx = 0,
				slot_pady = 4
			)
		)
		slots.pack(fill = "both", expand = True)
		
		rows = ensure(ui[5], "rows", list)
		
		def rebuild_table_head() :
			for w in table_head.winfo_children() :
				w.destroy()
			
			table_head.grid_columnconfigure(0, weight = 3)
			table_head.grid_columnconfigure(1, weight = 1)
			table_head.grid_columnconfigure(2, weight = 4)
			table_head.grid_columnconfigure(3, weight = 0)
			
			def head_entry(col, text, padx = (0, 0)) :
				e = Entry(
					table_head,
					font = contentFont,
					relief = "sunken",
					bd = 1,
					takefocus = 0
				)
				e.insert(0, text)
				e.config(state = "readonly")
				try :
					e.config(readonlybackground = table_head.cget("bg"))
				except :
					pass
				
				e.grid(row = 0, column = col, sticky = "ew", padx = padx, pady = (0, 2))
				return e
			
			head_entry(0, "그룹 이름", padx = (0, 0))
			head_entry(1, "점수", padx = (10, 0))
			head_entry(2, "감점 코멘트", padx = (10, 0))
			
			gutter = Frame(table_head)
			gutter.grid(row = 0, column = 3, sticky = "ns")
			table_head._gutter = gutter
		
		rebuild_table_head()
		
		def refresh_one_row_layout(name_entry, score_entry, comment_entry) :
			if use_comment == 1 :
				comment_entry.config(state = NORMAL)
			else :
				comment_entry.delete(0, END)
				comment_entry.config(state = DISABLED)
		
		def refresh_all_rows_layout() :
			for r in rows :
				refresh_one_row_layout(*r)
		
		def make_group_row(slot : Frame) :
			row = Frame(slot)
			row.pack(fill = "x", expand = True)

			row.grid_columnconfigure(0, weight = 3)
			row.grid_columnconfigure(1, weight = 1)
			row.grid_columnconfigure(2, weight = 4)
			
			name_entry = EnterEntry(row, font = contentFont)
			score_entry = EnterEntry(row, font = contentFont)
			comment_entry = EnterEntry(row, font = contentFont)
			
			name_entry.grid(row = 0, column = 0, sticky = "ew")
			score_entry.grid(row = 0, column = 1, sticky = "ew", padx = (10, 0))
			comment_entry.grid(row = 0, column = 2, sticky = "ew", padx = (10, 0))
			
			return name_entry, score_entry, comment_entry
		
		def rewire_entries() :
			p5_page.wire_enter_entries_linear(last_target = p5_page.next_btn, invoke_last = False)
			
			for name_entry, score_entry, comment_entry in rows :
				try :
					name_entry.clear_shift_enter_action()
					score_entry.clear_shift_enter_action()
					comment_entry.clear_shift_enter_action()
				except :
					pass
			
			if rows :
				if use_comment == 1 :
					rows[-1][2].set_shift_enter_invoke(plus_button)
				else :
					rows[-1][1].set_shift_enter_invoke(plus_button)
		
		def add_row() :
			slot = slots.add_one()
			if slot == None :
				return
			
			name_entry, score_entry, comment_entry = make_group_row(slot)
			rows.append((name_entry, score_entry, comment_entry))
			refresh_one_row_layout(name_entry, score_entry, comment_entry)
			rewire_entries()
			name_entry.focus_set()
		
		def remove_row() :
			if slots.count <= slots.min_count :
				return
			
			slots.remove_one()
			name_entry, score_entry, comment_entry = rows.pop()
			
			try :
				name_entry.destroy()
				score_entry.destroy()
				comment_entry.destroy()
			except :
				pass
			
			rewire_entries()
			
			if rows :
				rows[-1][0].focus_set()
		
		def finalize_groups() :
			nonlocal groups, wizard
			ui[5]["error_label"].config(text = "")
			
			tmp = []
			
			for name_entry, score_entry, comment_entry in ui[5]["rows"] :
				name = name_entry.get().strip()
				score = score_entry.get().strip()
				
				comment = ""
				if use_comment == 1 :
					comment = comment_entry.get().strip()
				
				if name == "" and score == "" and comment == "" :
					continue
				
				if name == "" or score == "" :
					ui[5]["error_label"].config(text = "그룹 이름과 점수를 모두 입력해 주세요.")
					return
				
				try :
					fscore = float(score)
				except :
					ui[5]["error_label"].config(text = f"그룹 점수 입력이 올바르지 않습니다 : {score}")
					return
				
				tmp.append({"name" : name, "score" : fscore, "tc_count" : None, "tcs" : [], "comment" : comment})
		
			if not tmp :
				ui[5]["error_label"].config(text = "최소 1개 이상의 그룹을 입력해 주세요.")
				return
			
			groups = tmp
			wizard = {"stage" : "group", "g" : 0, "t" : 0}
			
			sum_score = sum(g["score"] for g in tmp)
			if abs(sum_score - total_score) > 1e-9 :
				ui[5]["error_label"].config(text = f"그룹 점수 합({sum_score})이 총점({total_score})과 같아야 합니다.")
				return
			
			Page_6_0()
		
		pageStack.set_next(5, func = finalize_groups)
		
		plus_button.config(command = add_row)
		minus_button.config(command = remove_row)
		
		inited = ensure(ui[5], "_inited_rows", lambda : False)
		if not inited :
			ui[5]["_inited_rows"] = True
			
			for slot in slots.slots :
				rows.append(make_group_row(slot))
		
		rewire_entries()
		rebuild_table_head()
		refresh_all_rows_layout()
		
		try :
			ui[5]["scroll"].scroll_to_top()
		except :
			pass
		
		p5.after(0, sync_gutter)
		pageStack.show(5)
	
	def Page_6_0() :
		nonlocal groups, wizard, _mode_change
		
		p6_page = pageStack.pages[6]
		p6 = p6_page.content
		
		if 6 not in ui :
			ui[6] = {}
		
		frames = ensure(ui[6], "frames", dict)
		
		if _mode_change :
			_mode_change = False
			
			for k in list(frames.keys()) :
				if k.startswith("tc_") :
					try :
						frames[k].destroy()
					except :
						pass
					del frames[k]
					
					try :
						if k in ui[6] :
							del ui[6][k]
					except :
						pass
			
			for grp in groups :
				tcs = grp.get("tcs", [])
				for i, tc in enumerate(tcs) :
					if isinstance(tc, dict) :
						tc2 = {
							"input_lines" : tc.get("input_lines", [])
						}
						if Mode == 1 :
							tc2["modify_line"] = tc.get("modify_line", "")
						grp["tcs"][i] = tc2
		
		root_frame = ensure(ui[6], "root_frame", lambda : Frame(p6))
		if not getattr(root_frame, "_packed", False) :
			root_frame.pack(fill = "both", expand = True)
			root_frame._packed = True
		
		def show_key(key : str) :
			show_only(frames, key)
			pageStack.show(6)
		
		def make_group_frame(g : int) :
			key = f"g_{g}"
			box = ensure(ui[6], key, dict)
			
			if key not in frames :
				f = Frame(root_frame)
				frames[key] = f
				
				Label(
					f,
					text = f"[그룹 {g + 1} 설정]",
					width = 100,
					height = 1,
					fg = "blue",
					relief = "flat",
					font = headerFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 10
				).pack()
				
				box["desc_label"] = Label(
					f,
					text = f"그룹 \"{groups[g]['name']}\"의 테스트 케이스 개수를 입력하세요.",
					width = 100,
					height = 1,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 10
				)
				box["desc_label"].pack()
				
				entry = ensure(box, "tc_count_entry", lambda : EnterEntry(f, font = contentFont, justify = "center", width = 10))
				entry.pack(pady = (10, 5))
				
				err = ensure(box, "err", lambda : Label(f, text = "", fg = "red", font = contentFont, relief = "flat"))
				err.pack()
				
			box["desc_label"].config(text=f"그룹 {groups[g]['name']}의 테스트 케이스 개수를 입력하세요.")
			
			try :
				entry = box["tc_count_entry"]
				entry.delete(0, END)
				if groups[g].get("tc_count") :
					entry.insert(0, str(groups[g]["tc_count"]))
			except :
				pass
			
			try :
				entry = box["tc_count_entry"]
				entry.set_enter_invoke(p6_page.next_btn)
			except :
				pass
			
			try :
				box["tc_count_entry"].set_enter_invoke(p6_page.next_btn)
			except :
				pass
			
			def on_next() :
				box["err"].config(text = "")
				
				s = box["tc_count_entry"].get().strip()
				if not s.isnumeric() or int(s) <= 0 :
					box["err"].config(text = "테스크 케이스 개수는 1 이상의 정수여야 합니다.")
					return
				
				tc_count = int(s)
				
				old = groups[g].get("tcs", [])
				old_len = len(old)
				
				if tc_count > old_len :
					old.extend([None] * (tc_count - old_len))
				else :
					old = old[:tc_count]
				
				groups[g]["tc_count"] = tc_count
				groups[g]["tcs"] = old
				
				wizard["stage"] = "tc"
				wizard["t"] = 0
				Page_6_0()
			
			pageStack.set_next(6, func = on_next)
			
			return key
		
		def make_tc_frame(g : int, t : int) :
			key = f"tc_{g}_{t}"
			box = ensure(ui[6], key, dict)
			
			if key not in frames :
				f = Frame(root_frame)
				frames[key] = f
				
				box["title_label"] = Label(	
					f,
					text = f"[그룹 {g + 1} - 테스트 케이스 {t + 1} 설정]",
					width = 100,
					height = 1,
					fg = "blue",
					relief = "flat",
					font = headerFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 10
				)
				box["title_label"].pack()
				
				box["group_label"] = Label(
					f,
					text = f"그룹 이름 : {groups[g]['name']}\n",
					width = 100,
					height = 1,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 10
				)
				box["group_label"].pack()
				
				body = Frame(f)
				body.pack(fill = "both", expand = True, padx = 20, pady = (0, 10))
				body.grid_rowconfigure(0, weight = 1)
				body.grid_columnconfigure(0, weight = 1)
				body.grid_columnconfigure(1, weight = 1)
				
				left = Frame(body)
				left.grid(row = 0, column = 0, sticky = "nsew", padx = (0, 10))
				left.grid_rowconfigure(3, weight = 1)
				
				right = Frame(body)
				right.grid(row = 0, column = 1, sticky = "nsew", padx = (10, 0))
				right.grid_rowconfigure(1, weight = 1)
				
				def make_scrolled_text(parent, *, height = 10) :
					holder = Frame(parent)
					holder.grid_columnconfigure(0, weight = 1)
					holder.grid_rowconfigure(0, weight = 1)
					
					txt = Text(holder, font = contentFont, height = height, wrap = "none")
					xsb = Scrollbar(holder, orient = "horizontal", command = txt.xview)
					ysb = Scrollbar(holder, orient = "vertical", command = txt.yview)
					
					txt.configure(yscrollcommand = ysb.set, xscrollcommand = xsb.set)
					
					txt.grid(row = 0, column = 0, sticky = "nsew")
					ysb.grid(row = 0, column = 1, sticky = "ns")
					xsb.grid(row = 1, column = 0, sticky = "ew")
					
					return holder, txt
				
				row = 0
				if Mode == 1 :
					Label(
						left,
						text = "코드 첫 줄 수정사항을 입력하세요.",
						fg = "black",
						relief = "flat",
						font = contentFont,
						justify = "left",
						anchor = "w"
					).grid(row = row, column = 0, sticky = "w", pady = (0, 5))
					row += 1
					
					modify = ensure(box, "modify", lambda : EnterEntry(left, font = contentFont, justify = "left"))
					modify.grid(row = row, column = 0, sticky = "ew", pady = (0, 10))
					left.grid_columnconfigure(0, weight = 1)
					row += 1
					
					def goto_text(event = None) :
						try :
							box["input_text"].focus_set()
						except :
							pass
						return "break"
					
					modify.bind("<Return>", goto_text)
				
				Label(
					left,
					text = "코드 실행 시의 입력 내용을 입력하세요.",
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w"
				).grid(row = row, column = 0, sticky = "w", pady = (0, 5))
				row += 1
				
				input_holder, input_text = make_scrolled_text(left, height = 10)
				input_holder.grid(row = row, column = 0, sticky = "nsew", pady = (0, 8))
				box["input_text"] = input_text
				row += 1
				
				run_row = Frame(left)
				run_row.grid(row = row, column = 0, sticky = "ew")
				row += 1
				
				run_btn = ensure(box, "run_btn", lambda : EnterButton(run_row, text = "실행", width = 12))
				run_btn.pack(side = "left")
				
				reset_btn = ensure(box, "reset_btn", lambda : EnterButton(run_row, text = "초기화", width = 12))
				reset_btn.pack(side = "left", padx = (8, 0))
				
				ensure(box, "run_hint", lambda : \
		   			Label(
						run_row,
						text = "",
						font = contentFont,
						fg = "gray",
						relief = "flat"
					)
				).pack(side = "left", padx = (10, 0))
				
				err = ensure(box, "err", lambda : 
					Label(
						left,
						text = "",
						fg = "red",
						font = contentFont,
						relief = "flat"
					)
				)
				err.grid(row = row, column = 0, sticky = "w", pady = (6, 0))
				
				Label(
					right,
					text = "실행 결과(stdout / stderr) : ",
					width = 100,
					height = 1,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w"
				).grid(row = 0, column = 0, sticky = "w", pady = (0, 5))
				
				out_holder, out_text = make_scrolled_text(right, height = 10)
				out_holder.grid(row = 1, column = 0, sticky = "nsew")
				box["out_text"] = out_text
				box["out_text"].config(state = DISABLED)
			
			box["title_label"].config(text = f"[그룹 {g + 1} - 테스트 케이스 {t + 1} 설정]")
			box["group_label"].config(text = f"그룹 이름 : {groups[g]['name']}\n")
			
			def set_out_text(s: str):
				try:
					box["out_text"].config(state = NORMAL)
					box["out_text"].delete("1.0", "end")
					box["out_text"].insert("end", s)
				finally:
					box["out_text"].config(state = DISABLED)
			
			def set_locked(locked : bool) :
				state = DISABLED if locked else NORMAL
				
				if Mode == 1 and "modify" in box :
					try :
						box["modify"].config(state = state)
					except :
						pass
				
				try :
					box["input_text"].config(state = state)
				except :
					pass
				
				try :
					box["run_btn"].config(state = state)
				except :
					pass
			
			tc = groups[g]["tcs"][t]
				
			if isinstance(tc, dict) :
				try :
					box["input_text"].config(state = NORMAL)
					box["input_text"].delete("1.0", "end")
					box["input_text"].insert("1.0", "\n".join(tc.get("input_lines", [])))
				except :
					pass
				
				if Mode == 1 and "modify" in box :
					try :
						box["input_text"].config(state = NORMAL)
						box["modify"].delete(0, END)
						box["modify"].insert(0, tc.get("modify_line", ""))
					except :
						pass
					
					out = tc.get("stdout_lines", [])
					err = tc.get("stderr_lines", [])
					
					buf = []
					
					if out :
						buf.append("[stdout]\n" + "\n".join(out))
					else :
						buf.append("[stdout]\n(출력 없음)")
					
					if err :
						buf.append("\n[stderr]\n" + "\n".join(err))
					
					set_out_text("\n".join(buf) + "\n")
			
			if isinstance(tc, dict) and "stdout_lines" in tc :
				if not tc.get("stderr_lines") :
					set_locked(True)
				else :
					set_locked(False)
			else :
				set_locked(False)
			
			def reset_tc() :
				try :
					box["err"].config(text = "")
				except :
					pass
				
				try :
					box["err"].config(text = "")
				except :
					pass
				
				if Mode == 1 and "modify" in box :
					try :
						box["modify"].config(state = NORMAL)
						box["modify"].delete(0, END)
					except :
						pass
				
				try :
					box["input_text"].config(state = NORMAL)
					box["input_text"].delete("1.0", "end")
				except :
					pass
				
				set_out_text("")
				
				groups[g]["tcs"][t] = None
				set_locked(False)
				
				try :
					if Mode == 1 and "modify" in box :
						box["modify"].focus_set()
					else :
						box["input_text"].focus_set()
				except :
					pass
				
				try:
					box["run_hint"].config(text = "")
				except:
					pass
			
			def run() :
				box["err"].config(text = "")
				box["run_hint"].config(text = "")
				
				lines = get_text_lines(box["input_text"])
				
				modify_line = ""
				if Mode == 1 and "modify" in box :
					modify_line = box["modify"].get().rstrip("\n")
				
				try :
					if Mode == 1 :
						if not modify_line.strip() :
							box["err"].config(text = "코드 첫 줄 수정사항이 비어 있습니다.")
							return
						
						tmp_program = list(program_contents)
						tmp_program[0] = modify_line + "\n"
						
						proc = subprocess.run(
							["python", "-c", "".join(tmp_program)],
							input = "\n".join(lines) + "\n",
							capture_output = True,
							text = True
						)
					else :
						proc = subprocess.run(
							["python", program],
							input = "\n".join(lines) + "\n",
							capture_output = True,
							text = True
						)
				except :
					box["err"].config(text = f"실행 실패")
					return
				
				stdout_lines = proc.stdout.splitlines()
				stderr_lines = proc.stderr.splitlines()
				
				buf = []
				if stdout_lines :
					buf.append("[stdout]\n" + "\n".join(stdout_lines))
				else :
					buf.append("[stdout]\n(출력 없음)")
				
				if stderr_lines :
					buf.append("\n[stderr]\n" + "\n".join(stderr_lines))
				
				set_out_text("\n".join(buf) + "\n")
				
				groups[g]["tcs"][t] = {
					"input_lines": lines,
					"modify_line": modify_line,
					"stdout_lines": stdout_lines,
					"stderr_lines": stderr_lines,
					"ran_ok": (proc.stderr == "")
				}
				
				if proc.stderr == "" :
					box["run_hint"].config(text = "실행 완료")
					set_locked(True)
				else :
					box["run_hint"].config(text = "stderr 발생 (확인 필요)")
					set_locked(False)
			
			box["run_btn"].config(command = run)
			box["reset_btn"].config(command = reset_tc)
			
			def on_next() :
				box["err"].config(text = "")
				
				tc = groups[g]["tcs"][t]
				if not isinstance(tc, dict) or "stdout_lines" not in tc :
					box["err"].config(text = "'실행'을 눌러 출력을 확인해 주세요.")
					return
				
				if tc.get("stderr_lines") :
					box["err"].config(text = "stderr가 발생했습니다.")
					return
				
				wizard["t"] += 1
				if wizard["t"] >= groups[g]["tc_count"] :
					wizard["stage"] = "group"
					wizard["g"] += 1
					wizard["t"] = 0
				else :
					wizard["stage"] = "tc"
				
				Page_6_0()
			
			pageStack.set_next(6, func = on_next)
			
			bind_text_next(box["input_text"], box["run_btn"])
			
			def run_focus(event = None) :
				try :
					box["run_btn"].invoke()
				except :
					try :
						run()
					except :
						pass
				
				try :
					p6_page.next_btn.focus_set()
				except :
					pass
				
				return "break"
			
			box["input_text"].bind("<Control-Return>", run_focus)
			box["input_text"].bind("<Control-Enter>", run_focus)
			
			return key
		
		def clamp_wizard() :
			if wizard["g"] < 0 :
				wizard["g"] = 0
			if wizard["g"] > len(groups) :
				wizard["g"] = len(groups)
			
			if wizard["stage"] == "tc" :
				if wizard["g"] >= len(groups) or not groups[wizard["g"]].get("tc_count") :
					wizard["stage"] = "group"
					wizard["t"] = 0
				else :
					tc_count = groups[wizard["g"]]["tc_count"]
					if wizard["t"] < 0 :
						wizard["t"] = 0
					if wizard["t"] >= tc_count :
						wizard["t"] = tc_count - 1
		
		def on_prev_wizard() :
			if wizard["stage"] == "tc" :
				if wizard["t"] > 0 :
					wizard["t"] -= 1
				else :
					wizard["stage"] = "group"
					wizard["t"] = 0
				Page_6_0()
				return
			
			if wizard["g"] > 0 :
				prev_g = wizard["g"] - 1
				
				tc_count = groups[prev_g].get("tc_count")
				if tc_count and tc_count > 0 :
					wizard["g"] = prev_g
					wizard["stage"] = "tc"
					wizard["t"] = tc_count - 1
				else :
					wizard["g"] = prev_g
					wizard["stage"] = "group"
					wizard["t"] = 0
				
				Page_6_0()
				return
			
			Page_5_0()
		
		pageStack.set_prev(6, func = on_prev_wizard)
		
		clamp_wizard()
		
		if wizard["g"] >= len(groups) :
			Page_7_0()
			return
		
		g = wizard["g"]
		
		if wizard["stage"] == "group" :
			key = make_group_frame(g)
			show_key(key)
			
			try :
				ui[6][key]["tc_count_entry"].focus_set()
			except :
				pass
			
			return
		
		if wizard["stage"] == "tc" :
			t = wizard["t"]
			key = make_tc_frame(g, t)
			show_key(key)
			
			try :
				if Mode == 1 and "modify" in ui[6][key] :
					ui[6][key]["modify"].focus_set()
				else :
					ui[6][key]["input_text"].focus_set()
			except :
				pass
			return
		
		wizard["stage"] = "group"
		Page_6_0()
		return
	
	def collect_restrict_keywords() -> list[str] :
		if 2 not in ui or "entries" not in ui[2] :
			return []
		
		raw = []
		for e in ui[2]["entries"] :
			s = e.get().strip()
			if not s :
				continue
			raw.append(s)
		
		words = []
		for s in raw :
			words.extend([w for w in s.split() if w])
		
		seen = set()
		out = []
		for w in words :
			if w not in seen :
				seen.add(w)
				out.append(w)
		
		return out
	
	def build_tc_lines() -> list[str] :
		lines = []
		lines.append(f"filename_prefix : {filename_prefix}")
		lines.append(f"filename_suffix : {filename_suffix}")
		lines.append(f"mode : {Mode}")
		lines.append(f"restrict : {' '.join(collect_restrict_keywords())}")
		lines.append(f"total_score : {total_score}")
		lines.append(f"use_comment : {use_comment}")
		
		lines.append(f"group_count : {len(groups)}")
		
		for gi, grp in enumerate(groups) :
			lines.append(f"group{gi}_name : {grp['name']}")
			lines.append(f"group{gi}_score : {grp['score']}")
			if use_comment == 1 :
				lines.append(f"group{gi}_comment : {grp.get('comment', '')}")
			lines.append(f"group{gi}_tc_count : {grp.get('tc_count', 0)}")
			
			tcs = grp.get("tcs", [])
			lines.append(f"group{gi}_tc_total : {len(tcs)}")
			
			for ti, tc in enumerate(tcs) :
				if not isinstance(tc, dict) or "stdout_lines" not in tc :
					raise ValueError(f"그룹 {gi + 1}의 테스트 케이스 {ti + 1}이(가) 실행되지 않았습니다.")
				
				if tc.get("stderr_lines") :
					raise ValueError(f"그룹 {gi + 1}의 테스트 케이스 {ti + 1}에서 stderr가 발생했습니다.")
				
				if Mode == 1 :
					lines.append(f"group{gi}_tc{ti}_modify : {tc.get('modify_line', '')}")
				in_lines = tc.get("input_lines", [])
				out_lines = tc.get("stdout_lines", [])
				
				lines.append(f"group{gi}_tc{ti}_input_length : {len(in_lines)}")
				for k, s in enumerate(in_lines) :
					lines.append(f"group{gi}_tc{ti}_input_line{k} : {s}")
				
				lines.append(f"group{gi}_tc{ti}_output_length : {len(out_lines)}")
				for k, s in enumerate(out_lines) :
					lines.append(f"group{gi}_tc{ti}_output_line{k} : {s}")
		
		return lines
	
	def Page_7_0() :
		p7_page = pageStack.pages[7]
		p7 = p7_page.content
		
		if 7 not in ui :
			ui[7] = {}
		
		title = ensure(ui[7], "title", lambda : \
			Label(
				p7,
				text = "[테스트 케이스 파일 생성]",
				width = 100,
				height = 1,
				fg = "blue",
				relief = "flat",
				font = headerFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		title.pack()
		
		status = ensure(ui[7], "status", lambda : \
			Label(
				p7,
				text = "",
				height = 2,
				fg = "black",
				relief = "flat",
				font = contentFont,
				justify = "left",
				anchor = "w",
				padx = 10,
				pady = 10
			)
		)
		status.pack()
		
		detail = ensure(ui[7], "detail", lambda : Text(p7, font = contentFont, height = 18, wrap = "none"))
		detail.pack(fill = "both", expand = True, padx = 20, pady = (0, 20))
		detail.config(state = DISABLED)
		
		def set_detail(text : str) :
			detail.config(state = NORMAL)
			detail.delete("1.0", "end")
			detail.insert("end", text)
			detail.config(state = DISABLED)
		
		def generate() :
			if not filename_prefix.strip() and not filename_suffix.strip() :
				raise ValueError("접두사/접미사가 비어 있습니다.")
			
			if not os.path.exists(maindir) :
				raise ValueError(f"디렉토리가 존재하지 않습니다 : {maindir}")
			
			if not os.path.exists(program) :
				raise ValueError(f"정답 코드가 존재하지 않습니다 : {program}")
			
			if not groups :
				raise ValueError("그룹이 없습니다.")
			
			sum_score = sum(float(g["score"]) for g in groups)
			if abs(sum_score - float(total_score)) > 1e-9 :
				raise ValueError(f"그룹 점수 합({sum_score})이 총점({total_score})과 같아야 합니다.")
			
			for gi, g in enumerate(groups) :
				tc_count = g.get("tc_count", 0)
				if not isinstance(tc_count, int) or tc_count <= 0 :
					raise ValueError(f"그룹 {gi + 1}의 테스트 케이스 개수가 올바르지 않습니다.")
				if len(g.get("tcs", [])) != tc_count :
					raise ValueError(f"그룹 {gi + 1}의 테스트 케이스 개수와 입력된 개수가 일치하지 않습니다.")
			
			lines = build_tc_lines()
			with open(textfile, "w", encoding = "utf-8") as f :
				for line in lines :
					f.write(line + "\n")
			
			return lines
		
		pageStack.set_next(7, text = "종료", func = pageStack._finish)
		pageStack.show(7)
		
		try :
			status.config(text = "테스트 케이스를 생성하는 중입니다...\n잠시만 기다려 주세요.", fg = "black")
			lines = generate()
			status.config(text = "테스트 케이스 생성이 완료되었습니다.", fg = "black")
			set_detail("생성 완료\n\n" + "\n".join(lines[:200]) + "\n...\n(이하 생략)" if len(lines) > 200 else "")
			
			messagebox.showinfo("완료", f"테스트 케이스 생성 완료\n\n파일명 : \n{textfile}")
			pageStack._finish()
		except Exception as e :
			status.config(text = "오류가 발생했습니다.\n아래 내용을 확인해 주세요.", fg = "red")
			set_detail(str(e))
	
	# ==================================================
	
	Page_0_0()
	root.mainloop()

if __name__ == "__main__" :
	maketest()
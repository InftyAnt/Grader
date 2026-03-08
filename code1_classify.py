# code1_classify.py

import os, shutil, openpyxl, header
from dataclasses import dataclass
from tkinter import *

headerFont = ("맑은 고딕", 20)
contentFont = ("맑은 고딕", 12)

@dataclass
class Assignment :
	prefix : str
	suffix : str
	alias : str

def classify() :
	root = Tk()
	root.title("Classify")
	root.geometry("900x600")
	root.resizable(False, False)
	
	pageStack = header.PageStack(root, n_pages = 1)
	pageStack.pack(fill = "both", expand = True)
	
	p0 = pageStack.pages[0].content
	
	handoutdir = "handout"
	srcdir = "src"
	sample = "sample.xlsx"
	studentdir = "students"
	
	assignments : list[Assignment] = []
	prefix_entries : list[Entry] = []
	suffix_entries : list[Entry] = []
	alias_entries : list[Entry] = []
	
	def Scene00() :
		pass
	def make_pages() :
		pass
	def render_last_page() :
		pass
	def submit() :
		pass
	def try_make_student_dir() :
		pass
			
	Assignments = []
	
	prefix_entries = []
	suffix_entries = []
	alias_entries = []
	
	def Scene00() :
		Label(p0,
			text = "안내",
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
			p0,
			text = ("제출물을 분류합니다.\n"
					f"제출물은 {handoutdir} 디렉토리에 담겨 있어야 합니다. 해당 디렉토리를 먼저 확인해 주세요.\n"
					f"프로그램 실행 시 {srcdir} 디렉토리가 있다면 이를 삭제한 후 생성하므로 주의하시기 바랍니다.\n"
					"Enter 키를 눌러서 다음 입력 칸 또는 버튼으로 넘어갈 수 있습니다."),
			width = 100,
			height = 4,
			fg = "black",
			relief = "flat",
			font = contentFont,
			justify = "left",
			anchor = "w",
			padx = 10,
			pady = 0
		).pack()
		
		if not os.path.exists(handoutdir) or not os.path.isdir(handoutdir) :
			Label(
				p0,
				text = f"{handoutdir} 디렉토리가 존재하지 않습니다.",
				width = 100,
				height = 1,
				fg = "red",
				relief = "flat",
				font = contentFont
			).pack(pady = 20)
			return
		
		Label(
			p0,
			text = "채점할 과제의 수를 입력하세요.",
			width = 100,
			height = 1,
			fg = "black",
			relief = "flat",
			font = contentFont
		).pack(pady = 20)
		
		k_entry = header.EnterEntry(p0, font = contentFont, width = 10, justify = "center")
		k_entry.pack()
		
		genbtn = header.EnterButton(p0, text = "생성", command = lambda : make_pages(k_entry), width = 12)
		genbtn.pack(pady = 20)
		
		k_entry.set_enter_invoke(genbtn)
		
		k_entry.focus_set()
	
	def make_pages(k_entry : Entry) :
		try :
			k = int(k_entry.get())
		except:
			return
		
		if k <= 0 :
			return
		
		pageStack.add_pages(k + 1)
		
		if pageStack.n >= 2 :
			pageStack.lock_prev[1] = True
		
		pageStack.set_next(pageStack.n - 2, func = submit, text = "과제 탭 생성")
		
		pageStack.show(1)
		
		for idx in range(1, pageStack.n - 1) :
			content = pageStack.pages[idx].content
			if len(content.winfo_children()) == 0 :
				Label(
					content,
					text = ("채점할 과제들의 학번 기준 파일명 접두사와 접미사 및 과제의 별칭을 설정해 주세요.\n"
							"접미사 입력 시 확장자는 제외합니다. 없다면 비워 두세요.\n"
							"별칭은 코멘트를 남길 때 과제들을 분류하기 위해 사용됩니다. 별칭을 사용하지 않는다면 비워 두세요."),
					width = 100,
					height = 3,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 0
				).pack(pady = 20)
				Label(
					content,
					text = "[예시]",
					width = 100,
					height = 2,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 0
				).pack()
				Label(
					content,
					text = ("중간고사의 문제 1(파일 형식 mid_20xxxxxx_01.py)을 채점한다면\n"
							"접두사: mid_\n"
							"접미사: _01\n"
							"별칭: 중간고사 문제 1"),
					width = 100,
					height = 4,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 0
				).pack()
				
				Label(
					content,
					text = ("\n"
							f"{idx}번 과제 :\n"),
					width = 100,
					height = 3,
					fg = "black",
					relief = "flat",
					font = contentFont,
					justify = "left",
					anchor = "w",
					padx = 10,
					pady = 0
				).pack()
				
				grid = Frame(content)
				grid.pack(anchor = "w", padx = 20, pady = 20)
				
				Label(grid, text = "접두사", font = contentFont)\
					.grid(row = 0, column = 0, sticky = "e", padx = (0, 10), pady = 5)
				
				e1 = header.EnterEntry(grid, font = contentFont, width = 20)
				e1.grid(row = 0, column = 1, sticky = "w", pady = 5)
				
				Label(grid, text = "접미사", font = contentFont)\
					.grid(row = 1, column = 0, sticky = "e", padx = (0, 10), pady = 5)
				
				e2 = header.EnterEntry(grid, font = contentFont, width = 20)
				e2.grid(row = 1, column = 1, sticky = "w", pady = 5)
				
				Label(grid, text = "별칭", font = contentFont)\
					.grid(row = 2, column = 0, sticky = "e", padx = (0, 10), pady = 5)
				
				e3 = header.EnterEntry(grid, font = contentFont, width = 20)
				e3.grid(row = 2, column = 1, sticky = "w", pady = 5)
				
				pageStack.pages[idx].wire_enter_entries_linear()
				
				e1.focus_set()
				
				prefix_entries.append(e1)
				suffix_entries.append(e2)
				alias_entries.append(e3)
		
		if len(prefix_entries) > 0 :
			root.after(0, prefix_entries[0].focus_set)
	
	def render_last_page() :
		p_last = pageStack.pages[pageStack.n - 1].content
		header.clear_frame(p_last)
		
		ok = try_make_student_dir()
		
		if ok :
			Label(
				p_last,
				text = ("학생 제출물 디렉토리를 생성하였습니다.\n"
						f"{studentdir} 디렉토리를 확인하시기 바랍니다."),
				width = 100,
				height = 2,
				fg = "blue",
				relief = "flat",
				font = contentFont
			).pack(pady = 20)
		else :
			Label(
				p_last,
				text = (f"오류 : {sample} 파일을 찾을 수 없습니다.\n"
						f"{sample} 파일을 현재 디렉토리로 옮긴 후 재시도해 주세요."),
				width = 100,
				height = 2,
				fg = "red",
				relief = "flat",
				font = contentFont
			).pack(pady = 20)
			
			retry_btn = header.EnterButton(p_last, text = "재시도", command = render_last_page, width = 12)
			retry_btn.pack(pady = 20)
			retry_btn.focus_set()
	
	def submit() :
		L = len(prefix_entries)
		for i in range(L) :
			Assignments.append((prefix_entries[i].get(), suffix_entries[i].get(), alias_entries[i].get()))
		
		pageStack.lock_prev[pageStack.n - 1] = True
		
		pageStack.show(pageStack.idx + 1)
		
		if os.path.exists(srcdir) :
			shutil.rmtree(srcdir)
		
		os.mkdir(srcdir)
		
		for pre, post, alias in Assignments :
			dirname = os.path.join(srcdir, pre + "20xxxxxx" + post)
			os.mkdir(dirname)
			shutil.copy("grade.py", os.path.join(dirname, pre + "grade" + post + ".py"))
			with open(os.path.join(dirname, "alias.txt"), "w", encoding = "utf-8") as f :
				f.write(alias)
		
		render_last_page()
	
	def try_make_student_dir() :
		try :
			wb = openpyxl.load_workbook(sample)
			ws = wb.active

			n_student = 0
			while True :
				if ws.cell(row = n_student + 1, column = 1).value == None :
					break
				n_student += 1

			files = [f for f in os.listdir(handoutdir) if os.path.isfile(os.path.join(handoutdir, f))]

			if os.path.exists(studentdir) :
				shutil.rmtree(studentdir)
			
			os.mkdir(studentdir)

			for i in range(1, n_student + 1) :
				id = ws.cell(row = i, column = 2).value
				if type(id) != type('') :
					id = str(id)
				
				dir_id = os.path.join(studentdir, id)
				os.makedirs(dir_id, exist_ok = True)

			for f in files :
				file_id = f[:f.find("-")]
				file_kernel_name = f[f.find("_") + 1 : f.rfind("-")] + ".py"
				
				if not os.path.exists(os.path.join(studentdir, file_id)) :
					continue
				
				shutil.copy(os.path.join(handoutdir, f), os.path.join(studentdir, file_id, file_kernel_name))
				
			return True
		
		except :
			return False
	
	
	Scene00()
	root.mainloop()

if __name__ == "__main__" :
	classify()


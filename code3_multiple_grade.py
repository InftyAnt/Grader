# code3_multiple_grade.py

import openpyxl, os, sys, header
from grade import grade

import io
import contextlib

def _as_excel_number(x) :
	try :
		if isinstance(x, float) and x.is_integer() :
			return int(x)
	except :
		pass
	return x

def multiple_grade() :
	srcdir = "src"
	studentdir = "students"
	
	subdirs = [d for d in os.listdir(srcdir) if os.path.isdir(os.path.join(srcdir, d))]
	
	if len(subdirs) == 0 :
		header.quit("오류 : %s 디렉토리의 하위 디렉토리가 없습니다. classify부터 진행하시길 바랍니다." % srcdir)
	
	sample = "sample.xlsx"
	result = "result.xlsx"
	
	try :
		wb = openpyxl.load_workbook(sample)
	except :
		header.quit("오류 : %s 파일을 찾을 수 없습니다." % sample)
	ws = wb.active
		
	N = 0
	while True :
		if ws.cell(row = N + 1, column = 1).value == None :
			break
		N += 1

	ScoreList = [0.0] * (N + 1)
	CommentList = {}
	CatCommentList = [[] for _ in range(N + 1)]
	
	NameList = [""] * (N + 1)
	IdList = [""] * (N + 1)
	
	for s in range(1, N + 1) :
		NameList[s] = ws.cell(row = s, column = 1).value
		_id = ws.cell(row = s, column = 2).value
		if type(_id) != type('') :
			_id = str(_id)
		IdList[s] = _id
	
	Statistics = {}
	
	for dir in subdirs :
		splits = dir.split("20xxxxxx")
		maindir = os.path.join(srcdir, dir)
		if len(splits) != 2 :
			header.quit("오류 : %s 디렉토리는 유효하지 않습니다. 불필요한 디렉토리인 경우 삭제하시기 바랍니다." % maindir)
		
		prefix, suffix = splits
		
		alias_path = os.path.join(maindir, "alias.txt")
		alias = ""
		try :
			with open(alias_path, "r", encoding = "utf-8") as f :
				alias = f.read().strip()
		except :
			alias = ""
		
		if alias == "" :
			alias = dir
		
		CommentList[alias] = [[] for _ in range(N + 1)]
		Statistics[alias] = {"score" : [], "total_score" : 0, "not_submitted" : 0, "restriction" : 0}

		print()
		print("=" * 30)
		print(f"[{alias}] 채점 시작")
		print("=" * 30)
		
		for s in range(1, N + 1) :
			
			filename = prefix + IdList[s] + suffix + ".py"
			full_filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), studentdir, IdList[s], filename)
			
			if not os.path.exists(full_filename) :
				task_score = 0.0
				ScoreList[s] += 0.0
				Statistics[alias]["score"].append(0)
				Statistics[alias]["not_submitted"] += 1
				CommentList[alias][s] = ["미제출"]
			else :
				buf_out = io.StringIO()
				buf_err = io.StringIO()
				
				with contextlib.redirect_stdout(buf_out), contextlib.redirect_stderr(buf_err) :
					score, total_score, Comments = grade(full_filename, False, prefix, suffix)
				
				try :
					task_score = float(score)
				except :
					task_score = 0.0
				
				ScoreList[s] += task_score
				
				Statistics[alias]["score"].append(float(score))
				
				if s == 1 :
					Statistics[alias]["total_score"] = total_score
				
				if "키워드제한" in Comments :
					Statistics[alias]["restriction"] += 1
				
				for c in Comments :
					CommentList[alias][s].append(c)
			
			print(f"{IdList[s]} {NameList[s]} :")
			print(f"score : {task_score}")
			print(f"comment : {', '.join(CommentList[alias][s])}")
			print("=" * 30)
			
			if CommentList[alias][s] :
				CatCommentList[s].append(alias + " : " + ", ".join(CommentList[alias][s]))
		
		print()
	
	for s in range(1, N + 1) :
		ws.cell(row = s, column = 3).value = ScoreList[s]
		ws.cell(row = s, column = 4).value = " / ".join(CatCommentList[s])
		
	while True :
		try :
			wb.save(result)
			print("정보가 %s에 성공적으로 저장되었습니다." % result)
			print()
			break
		except :
			print("오류 : %s에 저장할 수 없습니다. 해당 파일이 열려 있는지 확인하세요." % result)
			print("파일을 닫은 후 Enter를 입력하여 다시 시도하세요.")
			sys.__stdin__.readline()
	
	for alias in Statistics :
		print("-" * 30)
		average = sum(Statistics[alias]["score"]) / N if N > 0 else 0.0
		total_score = Statistics[alias]["total_score"]
		not_submitted = Statistics[alias]["not_submitted"]
		restriction = Statistics[alias]["restriction"]
		print(alias)
		print(f"평균\t\t: {_as_excel_number(average)}점 / {total_score}점")
		print(f"미제출\t\t: {not_submitted}명")
		print(f"키워드제한\t: {restriction}명")
	print("-" * 30)
	print()
	

if __name__ == "__main__" :
	multiple_grade()
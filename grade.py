# grade.py

import sys, subprocess, os

def quit() :
	print("프로그램을 종료합니다.")
	sys.exit(0)

def quit(s : str) :
	print(s)
	quit()

def first_diff_index(a : str, b : str) :
    n = min(len(a), len(b))
    for i in range(n) :
        if a[i] != b[i] :
            return i
    if len(a) != len(b) :
        return n
    return -1

def _read_testcase_dict(testcasefile : str) :
	try :
		with open(testcasefile, "r", encoding = "utf-8") as f :
			tc = f.readlines()
	except :
		return None
	
	tc_dict = {}
	try :
		for line in tc :
			i = line.find(" : ")
			if i == -1 :
				continue
			key = line[:i]
			val = line[i + 3:]
			if val.endswith("\n") :
				val = val[:-1]
			tc_dict[key] = val
	except :
		return "FORMAT_ERROR"
	return tc_dict

def _get_int(tc_dict, key, default = None) :
	try :
		return int(tc_dict[key])
	except :
		return default

def _get_float(tc_dict, key, default = 0.0) :
	try :
		return float(tc_dict[key])
	except :
		return default

def grade(program : str, printing : bool, prefix : str, suffix : str) :
	current_filename = os.path.basename(__file__)
	i = current_filename.find("grade")
	j = current_filename.rfind(".py")
	if i == -1 or j == -1 or i >= j :
		quit(f"오류 : {current_filename}은 손상된 파일입니다.")
	
	testing = current_filename != "grade.py"
	filename_prefix = ""
	filename_suffix = ""
	
	if testing :
		filename_prefix = current_filename[:i]
		filename_suffix = current_filename[i + 5 : j]
	else :
		filename_prefix = prefix
		filename_suffix = suffix
	
	if printing : print()
	currdir = os.path.dirname(os.path.abspath(__file__))
	
	if testing :
		testcasefile = os.path.join(currdir, filename_prefix + "testcase" + filename_suffix + ".txt")
	else :
		testcasefile = os.path.join(currdir, "src", filename_prefix + "20xxxxxx" + filename_suffix, filename_prefix + "testcase" + filename_suffix + ".txt")
	
	tc_dict = _read_testcase_dict(testcasefile)
	if tc_dict == None or tc_dict == "FORMAT_ERROR" :
		if printing :
			print(f"오류 : {testcasefile}를 읽을 수 없거나 형식이 올바르지 않습니다.")
			print("프로그램을 종료합니다.")
		sys.exit(0)
	
	if testing :
		while True :
			id = input("학번을 입력하세요 : ")
			if id != "" and "/" not in id and "\\" not in id :
				break
			print("경고 : 올바른 입력이 아닙니다.")
		program = os.path.join(currdir, filename_prefix + id + filename_suffix + ".py")
	
	try :
		with open(program, "r", encoding = "utf-8") as f :
			program_contents = f.readlines()
	except :
		if printing :
			quit("오류 : 해당 파일이 존재하지 않습니다.")
	
	Mode = _get_int(tc_dict, "mode", 0)
	
	Restrictions = tc_dict.get("restrict", "").split()
	rCheck = []
	for r in Restrictions :
		for line in program_contents :
			if line.find(r) != -1 :
				rCheck.append(r)
				break
	
	total_score = _get_int(tc_dict, "total_score", 0)
	
	float_handle = _get_int(tc_dict, "float_handle", 1)
	
	use_comment = _get_int(tc_dict, "use_comment", 0)
	Comments = []
	
	sum_score = 0.0
	
	if len(rCheck) != 0 :
		if printing :
			print("경고 : 해당 코드에서 사용 제한 키워드가 발견되었습니다.")
			print("발견된 제한 키워드 :", ", ".join(rCheck))
		Comments = ["키워드제한"]
		total_score = 0
	else :
		group_count = _get_int(tc_dict, "group_count", None)
		
		if group_count != None:
			for gi in range(group_count):
				gname = tc_dict.get(f"group{gi}_name", f"group{gi}")
				g_score = _get_float(tc_dict, f"group{gi}_score", 0.0)
				g_tc_count = _get_int(tc_dict, f"group{gi}_tc_count", 0)
				g_tc_total = float(_get_int(tc_dict, f"group{gi}_tc_total", 0) or 0)
				
				g_comment = ""
				if use_comment:
					g_comment = tc_dict.get(f"group{gi}_comment", "")
				
				if g_tc_count <= 0:
					continue
				
				group_any_fail = False
				
				for ti in range(g_tc_count):
					if printing:
						print("-" * 30)
						print(f"[{gname}] Testcase {ti} : ", end="")
					
					N = _get_int(tc_dict, f"group{gi}_tc{ti}_input_length", 0)
					inputs = []
					for k in range(N):
						inputs.append(tc_dict.get(f"group{gi}_tc{ti}_input_line{k}", ""))
					
					M = _get_int(tc_dict, f"group{gi}_tc{ti}_output_length", 0)
					out_lines = []
					for k in range(M):
						out_lines.append(tc_dict.get(f"group{gi}_tc{ti}_output_line{k}", ""))
					answer = "\n".join(out_lines).rstrip("\n")

					output = ""
					err = ""
					tc_modify = ""

					if Mode == 1:
						tc_modify = tc_dict.get(f"group{gi}_tc{ti}_modify", "")
						if len(program_contents) == 0:
							program_contents.append(tc_modify + "\n")
						else:
							program_contents[0] = tc_modify + "\n"

						proc = subprocess.run(
							["python", "-c", "".join(program_contents)],
							input = "\n".join(inputs[1:]) + ("\n" if len(inputs) > 1 else "\n"),
							capture_output = True,
							text = True
						)
						output = proc.stdout.rstrip("\n")
						err = proc.stderr
					else:
						proc = subprocess.run(
							["python", program],
							input = "\n".join(inputs) + "\n",
							capture_output = True,
							text = True
						)
						output = proc.stdout.rstrip("\n")
						err = proc.stderr

					if err != "" :
						if printing :
							if testing :
								print("실행 오류 :")
								print(err)
							else :
								print("실행 오류")
						group_any_fail = True
					else :
						correct = output == answer
						if correct :
							if printing :
								print("맞았습니다!")
						else :
							group_any_fail = True
							if printing :
								print("틀렸습니다")
								print()
								if Mode == 1 :
									print("[수정사항]", tc_modify)
									print()
									
									print("[입력 내용]")
									for line in inputs :
										print(repr(line))
									print()
									
									print("[입력 실제 전달]")
									for line in inputs[1:] :
										print(repr(line))
									print()
								else :
									print("[입력 내용]")
									for line in inputs :
										print(repr(line))
									
									print()
								
								if testing :
									idx = first_diff_index(answer, output)
									start_idx = max(0, idx - 20)
									print("정답 :", repr(answer[start_idx : min(len(answer), start_idx + 40)]))
									print("출력 :", repr(output[start_idx : min(len(output), start_idx + 40)]))
				
				if not group_any_fail :
					sum_score += g_score
				elif g_comment and g_comment not in Comments:
					Comments.append(g_comment)
		
		else:
			T = _get_int(tc_dict, "tc_#", 0)
			Grades = [0] * T
			Scores = [0] * T
			cnt = 0
			
			for t in range(T) :
				if printing :
					print("-" * 30)
					print("Testcase #%-2d : " % (t + 1), end = '')
				
				N = _get_int(tc_dict, f"tc{t}_input_length", 0)
				inputs = []
				for n in range(N) :
					inputs.append(tc_dict.get(f"tc{t}_input_line{n}", ""))
				
				comment = ""
				if use_comment :
					comment = tc_dict.get(f"tc{t}_comment", "")
				
				score = _get_int(tc_dict, f"tc{t}_score", 0)
				Scores[t] = score
				
				output = ""
				err = ""
				
				if Mode == 1 :
					tc_modify = tc_dict.get(f"tc{t}_modify", "")
					if len(program_contents) == 0 :
						program_contents.append(tc_modify + "\n")
					else :
						program_contents[0] = tc_modify + "\n"
					
					proc = subprocess.run(
						["python", "-c", "".join(program_contents)],
						input = "\n".join(inputs[1:]) + "\n",
						capture_output = True,
						text = True
					)
					
					output = proc.stdout.rstrip("\n")
					err = proc.stderr
				else :
					proc = subprocess.run(
						["python", program],
						input = "\n".join(inputs) + "\n",
						capture_output = True,
						text = True
					)
					
					output = proc.stdout.rstrip("\n")
					err = proc.stderr
				
				M = _get_int(tc_dict, f"tc{t}_output_length", 0)
				tmplist = []
				for m in range(M) :
					tmplist.append(tc_dict.get(f"tc{t}_output_line{m}", ""))
				answer = "\n".join(tmplist).rstrip("\n")
				
				if err != "" :
					if printing :
						if testing :
							print("실행 오류 :")
							print(err)
						else :
							print("실행 오류")
					Grades[t] = 0
				else :
					if output == answer :
						if printing : print("맞았습니다!")
						Grades[t] = Scores[t]
						cnt += 1
					else :
						if printing :
							print("틀렸습니다")
							print()
							if testing :
								idx = first_diff_index(answer, output)
								start_idx = max(0, idx - 20)
								print("정답 :", repr(answer[start_idx : min(len(answer), start_idx + 40)]))
								print("출력 :", repr(output[start_idx : min(len(output), start_idx + 40)]))
						Grades[t] = 0
				
				if Grades[t] == 0 and comment != "" and comment not in Comments :
					Comments.append(comment)
			
			if printing :
				print("=" * 30)
				print("채점 결과 : %d개 / %d개" % (cnt, T))
			
			sum_score = float(sum(Grades))
	
	print("=" * 30)
	match float_handle :
		case 0 :
			if printing : print("점수 : %.02f점 / %d점" % (sum_score, total_score))
		case 1 :
			sum_score = int(sum_score)
			if printing : print("점수 : %d점 / %d점" % (sum_score, total_score))
		case 2 :
			sum_score = round(sum_score)
			if printing : print("점수 : %d점 / %d점" % (sum_score, total_score))
	
	return sum_score, total_score, Comments

if __name__ == "__main__" :
	grade("", True, "", "")
	
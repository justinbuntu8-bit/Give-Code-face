




#grade checker
Score1=float(input("Enter Score for course1: "))
Score2=float(input("Enter Score for course2: "))
Score3=float(input("Enter Score for course3: "))
if Score1<0 or Score1 >100 or Score2<0 or Score2 >100 or Score3<0 or Score3 >100:
  print("invalid Score, Please use numbers from zero to hundred")
else:
  if Score1>=85:
    grade1="A+"
  elif Score1>=80:
    grade1="A"
  elif Score1>=75:
    grade1="B+"
  elif Score1>=70:
    grade1="B"
  elif Score1>=65:
    grade1="C+"
  elif Score1>=60:
    grade1="C"
  elif Score1>=55:
    grade1="D+"
  elif Score1>=50:
    grade1="D"
  else:
    grade1="F"
  if Score1>=50:
    result1="Pass"
  else:
    result1="Fail"
  print("course1: ",grade1,":",result1,)


  # course2 Find letter grade
  if Score2>=85:
    grade2="A+"
  elif Score2>=80:
    grade2="A"
  elif Score2>=75:
    grade2="B+"
  elif Score2>=70:
    grade2="B"
  elif Score2>=65:
    grade2="C+"
  elif Score2>=60:
    grade2="C"
  elif Score2>=55:
    grade2="D+"
  elif Score2>=50:
    grade2="D"
  else:
    grade2="F"
  if Score2>=50:
    result2="Pass"
  else:
    result2="Fail"
  print("course2: ",grade2,":",result2,)

  #course3 Find letter grade
  if Score3>=85:
    grade3="A+"
  elif Score3>=80:
    grade3="A"
  elif Score3>=75:
    grade3="B=+"
  elif Score3>=70:
    grade3="B"
  elif Score3>=65:
    grade3="C+"
  elif Score3>=60:
    grade3="C"
  elif Score3>=55:
    grade3="D+"
  elif Score3>=50:
    grade3="D"
  else:
    grade3="F"
  if Score3>=50:
    result3="pass"
    print("course3: ",grade3,":",result3,)
  else:
    result3="fail"
    print("course3: ",grade3,":",result3,)

  # Finding Average
  Average=(Score1+Score2+Score3)/3
  print("Average: ",round(Average,2))

  #overall verdict; average must be 50 and no any course a person has failed
  if Average>=50 and result1=="Pass" and result2=="Pass" and result3=="Pass":
    print("Overall Verdict: Pass")
  else:
    print("Overall Verdict: Fail")

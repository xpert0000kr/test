# 학생 출석 확인 프로그램

students = ["김민준", "이서연", "박지훈"]

while True:  # 반복 시작

    num = int(input("학생 번호를 입력하세요 (1~3): "))

    # 번호가 맞는지 확인
    if 1 <= num <= 3:

        attend = input("출석 여부를 입력하세요 (출석/결석): ")

        # 출석 여부 출력
        if attend == "출석":
            print(students[num-1], "학생은 출석입니다.")

        else:
            print(students[num-1], "학생은 결석입니다.")

    else:
        print("잘못된 번호입니다.")

    # 계속 확인할지 묻기
    retry = input("계속 확인하시겠습니까? (예/아니오): ")

    if retry != "예":
        break

print("프로그램 종료")

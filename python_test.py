import mysql.connector

print("=== 파일 시작 ===")
print("Python 실행 경로:", sys.executable)

try:
    print("MySQL 연결 시도 전")
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",        # 실제 root 비밀번호로 변경
        database="python_test",
        connection_timeout=3     # 3초 타임아웃
    )
    print("MySQL 연결 시도 후")

    if connection.is_connected():
        print("✅ MySQL에 성공적으로 연결되었습니다.")
    else:
        print("❌ 연결 실패!")

except Error as e:
    print("❌ MySQL 에러 발생:", e)

except Exception as ex:
    # mysql.connector 외 예외 잡기
    print("❌ 일반 예외 발생:", ex)

finally:
    try:
        if 'connection' in locals() and connection.is_connected():
            connection.close()
            print("MySQL 연결 종료 완료")
    except Exception as e:
        print("❌ 연결 종료 중 에러:", e)

print("=== 파일 끝 ===")

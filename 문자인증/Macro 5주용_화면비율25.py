import datetime
import pyautogui
import time
from urllib import request
#75247
def server_time():
    server_time=datetime.datetime.strptime(time.strftime("%Y %m %d %H:%M:%S",time.strptime(request.urlopen('https://yeyak.seoul.go.kr').headers['Date'],'%a, %d %b %Y %H:%M:%S %Z')),"%Y %m %d %H:%M:%S")+datetime.timedelta(hours=9)
    return server_time
def Sequence(Date_X,Date_Y,start_time):

    ##############################################
    pyautogui.sleep(1)  # 페이지 로딩 대기 1.2 >> 1.5 (0730) / 주말 1
    ##############################################
    pyautogui.click(x=Date_X, y=Date_Y, button='left', clicks=2, interval=0.05)
    pyautogui.click(x=1000, y=356,button='left', clicks=2, interval=0.05)  #시간표 스크롤 내리기

    #평일
    pyautogui.press('PageDown')
    pyautogui.sleep(0.3)
    #pyautogui.click(x=965, y=387,button='left')
    pyautogui.click(x=965, y=368, button='left')
    #주말
    #pyautogui.click(x=965, y=357, button='left')  # 10~12시 선택

    pyautogui.sleep(0.4)
    pyautogui.press('TAB')
    pyautogui.press('Enter')
    pyautogui.sleep(0.4)

    pyautogui.click(x=986, y=480, button='left', clicks=2, interval=0.05)  # 일반 라이트
    pyautogui.press('TAB')
    pyautogui.press('Enter')
    pyautogui.sleep(0.4)

    pyautogui.press('PageDown')
    pyautogui.sleep(0.4)
    pyautogui.click(x=889, y=330, button='left', clicks=2, interval=0.1)  # 인증번호란 클릭
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('TAB')
    pyautogui.press('Enter')
    pyautogui.sleep(0.4)

    pyautogui.click(x=910, y=1026,button='left')  #전체동의 클릭
    pyautogui.press('TAB')
    pyautogui.press('TAB')
    pyautogui.press('Enter')                     #예약하기 누름
    pyautogui.sleep(0.5)

    # #########################################################
    while datetime.datetime.now()<start_time+datetime.timedelta(seconds=6):
        time.sleep(0.01)
        print('대기 중')
        if datetime.datetime.now()>=start_time+datetime.timedelta(seconds=6):
            print('시작:',datetime.datetime.now())
            break

    pyautogui.press('Enter')                   #예약하기 완료


#예약날 지정 /수정사항 입력
###################################################

pyautogui.PAUSE=0.02
start_time=datetime.datetime(2024,10,10,6,0,3,300000) #주말은 딜레이 +3.5
                             #년,#월,#일,#시,#분,#초,#미리초
Date_X=813
Date_Y=388
Date_X_weekend=813
Date_Y_weekend=364
###################################################

now = datetime.datetime.now()
ready_time=start_time-datetime.timedelta(minutes=1)
print("예약타겟시간:",start_time)
print("예약준비시간:",ready_time)

while datetime.datetime.now()<ready_time:
    pyautogui.click(x=330, y=609,button='left')   #공백클릭 (새로고침을 위함)
    pyautogui.press('F5')
    pyautogui.press('Enter')
    if datetime.datetime.now()>=ready_time:
        break
    time.sleep(30)

while datetime.datetime.now()<start_time:
    pyautogui.click(x=330, y=609,button='left')   #공백클릭 (새로고침을 위함)
    pyautogui.press('F5')
    pyautogui.press('Enter')
    if datetime.datetime.now()>start_time:
        break
    time.sleep(1) #주말은 1.5


#새로고침 한번 더 하고 시작
pyautogui.click(x=330, y=609,button='left')     #공백클릭 (새로고침을 위함)
pyautogui.press('F5')
pyautogui.press('Enter')


seq_start=datetime.datetime.now()
#########################################################
#월 넘기기
pyautogui.sleep(2)  # 페이지 로딩 대기
pyautogui.click(x=330, y=609, button='left')
pyautogui.sleep(0.2)
pyautogui.click(x=330, y=609, button='left')
pyautogui.sleep(0.2)
# pyautogui.click(x=846, y=300, button='left') #월 넘기기
# pyautogui.sleep(0.4)
pyautogui.click(x=Date_X_weekend, y=Date_Y_weekend,button='left',clicks=2,interval=0.1)  #날짜선택
pyautogui.sleep(0.3)
pyautogui.click(x=972, y=398,button='left',clicks=2,interval=0.1) #예약하기 선택
time.sleep(2)
############################################

Sequence(Date_X,Date_Y,start_time)

seq_end=datetime.datetime.now()
print("실행완료:",seq_end-seq_start)
print("완료시간:",seq_end)
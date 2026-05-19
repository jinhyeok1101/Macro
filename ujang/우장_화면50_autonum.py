import datetime
import time
import glob
import CaptchaCracker as cc
import os
import pyscreenshot as ImageGrab
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
os.environ["CUDA_DEVICE_ORDER"] = "PCI_BUS_ID"
import tensorflow
import pyautogui
pyautogui.FAILSAFE=False

import random
def pos_rand_X():
    A=random.randrange(-50,50)/10
    return A
def pos_rand_Y():
    A=random.randrange(-30,30)/10
    return A
def sleep_rand():
    A=random.randrange(0,20)/100
    return A

def get_target(Get_x,Get_y):
    im=ImageGrab.grab(bbox=(Get_x,Get_y,Get_x+70,Get_y+25))
    im.save('C:/Users/jinhyeok/PycharmProjects/Macro/venv/UJ_target50/target.png')

def learn_img():
    img_path_list = glob.glob('C:/Users/jinhyeok/PycharmProjects/Macro/venv/UJ_sample50/*.png')    #학습 데이터 이미지 경로 (파일명이 숫자와 같아야함)
    img_width = 70 #이미지 넓이
    img_height = 25 #이미지 높이
    CM = cc.CreateModel(img_path_list, img_width, img_height)   #학습모델 생성
    model = CM.train_model(epochs=100)  #반복 학습 시작
    model.save_weights('C:/Users/jinhyeok/PycharmProjects/Macro/venv/weights33/weights.h5')    #학습 결과 가중치 저장

def result_img():
    target_img_path = 'C:/Users/jinhyeok/PycharmProjects/Macro/venv/UJ_target50/target.png'
    img_width = 70 #타켓 이미지 넓이
    img_height = 25 #타켓 이미지 높이
    img_length = 6  #타켓 이미지가 포함한 문자 수
    img_char = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}   #타켓 이미지안에 포함된 문자들
    weights_path = 'C:/Users/jinhyeok/PycharmProjects/Macro/venv/weights33/UJ_weights.h5' #학습 결과 가중치 경로
    AM = cc.ApplyModel(weights_path, img_width, img_height, img_length, img_char)   #결과 가중치를 가지는 모델 생성
    pred = AM.predict(target_img_path)  #결과 도출
    return pred



pyautogui.PAUSE=0.02 #0.015 > 0.02

Time_X=1533
Time_Y=525 # +30 시 다음 타임
###################################
Change_X=1080
Change_Y=900
Terminal_X=700
Terminal_Y=950
Get_X=1490
Get_Y=855
Input_X=1510
Input_Y=895
Start_X=1650
Start_Y=635
Get_X2=1333
Get_Y2=815
Input_X2=1350
Input_Y2=855

pre_pred=result_img()
print(pre_pred)

input("시작할까요?")
pyautogui.click(x=Change_X, y=Change_Y,button='left')
pyautogui.press('PageDown')
pyautogui.press('PageDown')
pyautogui.sleep(0.3)

pyautogui.click(x=Time_X, y=Time_Y,button='left')
get_target(Get_X,Get_Y)
pred=result_img()
pyautogui.click(x=Input_X, y=Input_Y,button='left')  #첫 자동입력 
pyautogui.write(pred)
pyautogui.press('TAB')
pyautogui.press('Enter')
pyautogui.sleep(0.3)
pyautogui.press('Enter')
pyautogui.press('TAB')
pyautogui.press('Enter')

##데탑전용 한번 더
pred=result_img()
##

#대기 중# 
pyautogui.click(x=Terminal_X, y=Terminal_Y,button='left',clicks=2) #터미널 칸 클릭
input("Enter 누르면 실행:")
#대기 끝#

pyautogui.click(x=Change_X, y=Change_Y,button='left')
pyautogui.click(x=Start_X, y=Start_Y,button='left')  # 참가인원
pyautogui.press('6')
pyautogui.press('TAB')
pyautogui.press('TAB')
pyautogui.write('tennis')
pyautogui.press('TAB',presses=5,interval=0.1)
pyautogui.press('SPACE')
pyautogui.press('TAB',presses=3,interval=0.1)
get_target(Get_X2,Get_Y2)
pred2=result_img()
pyautogui.click(x=Input_X2, y=Input_Y2,button='left') #둘째 이미지 위치
pyautogui.write(pred2)
pyautogui.press('TAB')
pyautogui.press('Enter')
pyautogui.sleep(0.3)
pyautogui.press('Enter')
pyautogui.press('TAB')
pyautogui.press('Enter')


 







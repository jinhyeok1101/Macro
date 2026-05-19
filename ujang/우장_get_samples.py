import pyscreenshot as ImageGrab
import glob
import CaptchaCracker as cc
import os
import pyautogui
import time
def sleep_rand():
    A=random.randrange(0,20)/100
    return A

def get_sample():
    for i in range(0,15):
        pyautogui.click(x=1592, y=872) # 50
        time.sleep(1)
        im = ImageGrab.grab(bbox=(1490, 855, 1490+70, 855+25))  # 화면 25
        im.save('C:/Users/jinhyeok/PycharmProjects/Macro/venv/UJ_target50/'+str(i)+'.png')
        print(i)

def learn_img():
    img_path_list = glob.glob('C:/Users/jinhyeok/PycharmProjects/Macro/venv/UJ_sample50/*.png')    #학습 데이터 이미지 경로 (파일명이 숫자와 같아야함)
    img_width = 70 #타겟 이미지 [70.35] [50.20]
    img_height = 25
    CM = cc.CreateModel(img_path_list, img_width, img_height)   #학습모델 생성
    model = CM.train_model(epochs=1000)  #반복 학습 시작
    model.save_weights('C:/Users/jinhyeok/PycharmProjects/Macro/venv/weights33/UJ_weights.h5')    #학습 결과 가중치 저장

def result_img(target_img_path):
    img_width = 70 #타켓 이미지    [110,35]
    img_height = 25
    img_length = 6  #타켓 이미지가 포함한 문자 수
    img_char = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}   #타켓 이미지안에 포함된 문자들
    weights_path = 'C:/Users/jinhyeok/PycharmProjects/Macro/venv/weights33/UJ_weights.h5' #학습 결과 가중치 경로
    AM = cc.ApplyModel(weights_path, img_width, img_height, img_length, img_char)   #결과 가중치를 가지는 모델 생성
    pred = AM.predict(target_img_path)  #결과 도출
    return pred

#get_sample()
#learn_img()
target_list = glob.glob('C:/Users/jinhyeok/PycharmProjects/Macro/venv/UJ_target50/*.png')
for target_img_path in target_list:
    pred=result_img(target_img_path)
    print(pred)




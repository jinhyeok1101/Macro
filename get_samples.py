import pyscreenshot as ImageGrab
import glob
import CaptchaCracker as cc
import os
import pyautogui
import time

def get_sample():
    for i in range(0,310):
        #pyautogui.click(x=940, y=340) # 50
        #pyautogui.click(x=940, y=543) # 33
        pyautogui.click(x=940, y=225)  # 25
        time.sleep(1)
        #im=ImageGrab.grab(bbox=(768,335,878,370)) 화면 50
        #im=ImageGrab.grab(bbox=(830,540,900,565)) #화면 33
        im = ImageGrab.grab(bbox=(860, 225, 860+50, 225+20))  # 화면 25
        im.save('C:/Users/jinhyeok/PycharmProjects/Macro/venv/target25/'+str(i)+'.png')
        print(i)

def learn_img():
    img_path_list = glob.glob('C:/Users/jinhyeok/PycharmProjects/Macro/venv/sample25/*.png')    #학습 데이터 이미지 경로 (파일명이 숫자와 같아야함)
    img_width = 50 #타겟 이미지 [70.35] [50.20]
    img_height = 20
    CM = cc.CreateModel(img_path_list, img_width, img_height)   #학습모델 생성
    model = CM.train_model(epochs=1000)  #반복 학습 시작
    model.save_weights('C:/Users/jinhyeok/PycharmProjects/Macro/venv/weights25/weights.h5')    #학습 결과 가중치 저장

def result_img(target_img_path):
    img_width = 70 #타켓 이미지    [110,35]
    img_height = 25
    img_length = 6  #타켓 이미지가 포함한 문자 수
    img_char = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}   #타켓 이미지안에 포함된 문자들
    weights_path = 'C:/Users/jinhyeok/PycharmProjects/Macro/venv/weights33/weights.h5' #학습 결과 가중치 경로
    AM = cc.ApplyModel(weights_path, img_width, img_height, img_length, img_char)   #결과 가중치를 가지는 모델 생성
    pred = AM.predict(target_img_path)  #결과 도출
    return pred

#get_sample()
#learn_img()
target_list = glob.glob('C:/Users/jinhyeok/PycharmProjects/Macro/venv/target25/*.png')
for target_img_path in target_list:
    pred=result_img(target_img_path)
    print(pred)




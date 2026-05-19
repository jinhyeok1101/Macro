import datetime
import time
import glob
import CaptchaCracker as cc
import os
import pyscreenshot as ImageGrab

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "1"
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
import tensorflow
import pyautogui

pyautogui.FAILSAFE = False
import random


class MacroConfig:
    """매크로 설정을 관리하는 클래스"""

    def __init__(self, weeks=6):
        # 기본 설정
        self.PAUSE = 0.03  # 0.02 에서 문제됨
        self.FAILSAFE = False

        # 주차별 Y축 조정
        if weeks == 6:
            add_Y = 18  # 6주 +18
        else:
            add_Y = 0  # 5주 이하 +0

        # 고정 좌표 설정
        self.GET_X = 830
        self.GET_Y = 540 + add_Y  # 주차별 조정
        self.DATE_X_WEEKEND = 920
        self.DATE_Y_WEEKEND = 395

        # 파일 경로
        self.TARGET_PATH = "D:/Macro/target33/target.png"
        self.SAMPLE_PATH = "D:/Macro/sample33/*.png"
        self.WEIGHTS_PATH = "D:/Macro/weights33/weights.h5"

        # 이미지 설정
        self.IMG_WIDTH = 70
        self.IMG_HEIGHT = 25
        self.IMG_LENGTH = 6
        self.IMG_CHAR = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}

        # 시간 설정
        self.READY_TIME_OFFSET = 150  # 초
        self.PRE_EXECUTION_WAIT = 4  # 초


class MacroController:
    """매크로 실행을 관리하는 클래스"""

    def __init__(
        self, config: MacroConfig, login_x=818, login_y=375, date_x=890, date_y=403
    ):
        self.config = config
        self.login_x = login_x
        self.login_y = login_y
        self.date_x = date_x
        self.date_y = date_y
        pyautogui.PAUSE = config.PAUSE
        pyautogui.FAILSAFE = config.FAILSAFE
        # 모델 미리 로딩
        self.apply_model = cc.ApplyModel(
            config.WEIGHTS_PATH,
            config.IMG_WIDTH,
            config.IMG_HEIGHT,
            config.IMG_LENGTH,
            config.IMG_CHAR,
        )

    def pos_rand_X(self):
        """X축 랜덤 위치 생성"""
        return random.randrange(-50, 50) / 10

    def pos_rand_Y(self):
        """Y축 랜덤 위치 생성"""
        return random.randrange(-30, 30) / 10

    def sleep_rand(self):
        """랜덤 대기 시간 생성"""
        return random.randrange(0, 20) / 100

    def move_to_next_month(self):
        """월(달) 넘기기 동작을 수행합니다."""
        pyautogui.moveTo(815, 325, 0.2 + self.sleep_rand())
        pyautogui.click(button="left")

    def get_target(self, Get_x, Get_y):
        """타겟 이미지 캡처"""
        im = ImageGrab.grab(
            bbox=(
                Get_x,
                Get_y,
                Get_x + self.config.IMG_WIDTH,
                Get_y + self.config.IMG_HEIGHT,
            )
        )
        im.save(self.config.TARGET_PATH)

    def learn_img(self):
        """이미지 학습 모델 생성"""
        img_path_list = glob.glob(self.config.SAMPLE_PATH)
        CM = cc.CreateModel(
            img_path_list, self.config.IMG_WIDTH, self.config.IMG_HEIGHT
        )
        model = CM.train_model(epochs=100)
        model.save_weights(self.config.WEIGHTS_PATH)

    def result_img(self):
        """이미지 인식 결과 반환"""
        pred = self.apply_model.predict(self.config.TARGET_PATH)
        if "[" in pred:
            pred = 11111
        return pred

    def login(self, Login_X, Login_Y, Block=True, next_month=False):
        """로그인 프로세스"""
        login_start = datetime.datetime.now()

        # 예약하기 버튼 클릭
        pyautogui.moveTo(
            980 + self.pos_rand_X() * 2,
            470 + self.pos_rand_Y(),
            3 + self.sleep_rand(),
            pyautogui.easeOutQuad,
        )
        pyautogui.click(button="left")

        # 확인 버튼 클릭
        pyautogui.moveTo(
            1130 + self.pos_rand_X(),
            190 + self.pos_rand_Y(),
            3 + self.sleep_rand(),
            pyautogui.easeOutQuad,
        )
        pyautogui.click(button="left")

        # 로그인 버튼 클릭
        pyautogui.moveTo(
            920 + self.pos_rand_X() * 2,
            300 + self.pos_rand_Y(),
            5 + self.sleep_rand(),
            pyautogui.easeOutQuad,
        )
        pyautogui.click(button="left")
        pyautogui.sleep(5 + self.sleep_rand())

        # 관심 버튼 클릭
        pyautogui.moveTo(
            1080,
            375,
            5 + self.sleep_rand(),
            pyautogui.easeOutQuad,
        )
        pyautogui.click(button="left")
        pyautogui.sleep(2 + self.sleep_rand())

        # 로그인2 버튼 클릭
        pyautogui.moveTo(
            1080 + self.pos_rand_X() * 2,
            450 + self.pos_rand_Y(),
            5 + self.sleep_rand(),
            pyautogui.easeOutQuad,
        )
        pyautogui.click(button="left")
        pyautogui.sleep(10 + self.sleep_rand())

        # 팝업 제거
        pyautogui.moveTo(576, 426, self.sleep_rand() * 10, pyautogui.easeOutQuad)
        pyautogui.click(button="left")
        pyautogui.sleep(1)

        if Block == False:
            # 월 넘기기 (필요시)
            if next_month == True:
                self.move_to_next_month()

            # 빈 날 클릭
            pyautogui.moveTo(Login_X, Login_Y, 2 + self.sleep_rand())
            pyautogui.click(button="left", clicks=2, interval=0.2)

            # 예약하기 누르기
            pyautogui.moveTo(980, 470, 1 + self.sleep_rand())
            pyautogui.click(button="left")
            pyautogui.sleep(10)

        login_end = datetime.datetime.now()
        print("login:", login_end - login_start)

    def sequence(self, Date_X, Date_Y, weeks=6, test=False):
        """예약 시퀀스 실행"""
        # 주차별 Y축 조정
        if weeks == 6:
            add_week = 20
        elif weeks == 5:
            add_week = 0
        else:
            add_week = 0

        pyautogui.sleep(1.2 + 0.3)  # 1.4도 가능하나 9초 넘기려고함.

        # 날짜 선택
        pyautogui.click(
            x=Date_X + self.pos_rand_X(),
            y=Date_Y + self.pos_rand_Y(),
            button="left",
            clicks=2,
            interval=0.05 + self.sleep_rand() / 2,
        )

        # 시간표 스크롤
        pyautogui.moveTo(1020, 400, 0.2)
        pyautogui.click(button="left", clicks=2, interval=0.05)

        # 평일 시간 선택
        #pyautogui.press("PageDown")
        pyautogui.moveTo(965, 720, 0.2, pyautogui.easeOutQuad)
        #pyautogui.moveTo(965, 440, 0.2, pyautogui.easeOutQuad)
        
        pyautogui.click(button="left")
        pyautogui.sleep(0.3)
        pyautogui.press("TAB")
        pyautogui.press("Enter")

        # 일반 라이트 선택
        pyautogui.moveTo(1000, 540 + add_week, 0.3, pyautogui.easeOutQuad)
        #pyautogui.moveTo(1000, 560 + add_week, 0.3, pyautogui.easeOutQuad)
        pyautogui.click(button="left", clicks=1)
        pyautogui.press("TAB")
        pyautogui.press("Enter")
        pyautogui.sleep(0.3)
        pyautogui.press("PageDown")
        pyautogui.sleep(0.3)

        # 자동등록방지 처리
        self.get_target(self.config.GET_X, self.config.GET_Y)
        pred = self.result_img()

        # 인증번호 입력
        pyautogui.moveTo(850, 577 + add_week, self.sleep_rand(), pyautogui.easeOutQuad)
        pyautogui.click(button="left", clicks=1)
        pyautogui.write(pred)
        pyautogui.press("TAB")
        pyautogui.press("Enter")
        pyautogui.sleep(0.3)
        pyautogui.press("PageDown")

        # 전체동의 및 예약 완료
        pyautogui.moveTo(900, 935 - 7, 0.3)
        pyautogui.click(button="left")
        pyautogui.press("TAB")
        pyautogui.press("TAB")
        pyautogui.press("Enter")
        pyautogui.sleep(0.3)
        if test == False:
            pyautogui.press("Enter")

    def run_macro(self, start_time, weeks=6, next_month=True, test=True):
        """매크로 실행 메인 함수"""
        now = datetime.datetime.now()
        ready_time = start_time - datetime.timedelta(
            seconds=self.config.READY_TIME_OFFSET
        )

        print("예약타겟시간:", start_time)
        print("예약준비시간:", ready_time)

        # 준비 시간까지 대기
        while datetime.datetime.now() < ready_time:
            pyautogui.click(x=330, y=609, button="left")
            if datetime.datetime.now() >= ready_time:
                break
            time.sleep(30)

        # 로그인
        self.login(self.login_x, self.login_y, Block=False, next_month=next_month)
        pyautogui.moveTo(x=330, y=600)

        # 실행 전 대기
        while datetime.datetime.now() < start_time - datetime.timedelta(
            seconds=self.config.PRE_EXECUTION_WAIT
        ):
            if datetime.datetime.now() > start_time - datetime.timedelta(
                seconds=self.config.PRE_EXECUTION_WAIT
            ):
                break
            time.sleep(0.5)

        # 사전 예측
        pre_pred = self.result_img()
        print(pre_pred)

        # 정확한 시간까지 대기
        while datetime.datetime.now() < start_time:
            time.sleep(0.05)
            if datetime.datetime.now() >= start_time:
                break

        # 새로고침 및 실행
        pyautogui.click(x=330, y=609, button="left")
        pyautogui.press("F5")
        pyautogui.moveTo(self.date_x, self.date_y, 0.1 + self.sleep_rand())
        pyautogui.press("Enter")

        seq_start = datetime.datetime.now()
        self.sequence(self.date_x, self.date_y, weeks=weeks, test=test)
        seq_end = datetime.datetime.now()

        print("실행완료:", seq_end - seq_start)
        print("완료시간:", seq_end)


def main():
    """메인 실행 함수"""
    # 설정 초기화
    weeks = 6
    login_x = 820  # 로그인 X 좌표
    login_y = 430  # 로그인 Y 좌표 15씩
    date_x = 860#920  # 날짜 X 좌표
    date_y = 460  # 날짜 Y 좌표 20씩
    config = MacroConfig(weeks=weeks)
    # 시작 시간 설정
    start_time = datetime.datetime(2026, 4, 20, 6, 0, 0, 000000)
    # 매크로 컨트롤러 생성 및 실행
    controller = MacroController(config, login_x, login_y, date_x, date_y)
    controller.run_macro(start_time, weeks=weeks, next_month=False, test=True)


if __name__ == "__main__":
    main()

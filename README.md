# Macro - 예약 자동화 매크로

pyautogui로 마우스/키보드를 제어하고, CaptchaCracker(TensorFlow)로 캡차를 자동 인식하는 예약 매크로.

## 요구사항

- Windows 10/11
- Python 3.12
- 화면 비율 33% (브라우저 줌)

## 새 PC 설치 방법

### 1. Python 3.12 설치

https://www.python.org/downloads/ 에서 Python 3.12 다운로드 및 설치.

> 설치 시 **"Add Python to PATH"** 반드시 체크

### 2. 레포 클론

```bash
git clone https://github.com/jinhyeok1101/Macro.git
cd Macro
```

### 3. uv 설치 (패키지 매니저)

```bash
pip install uv
```

### 4. 의존성 설치

```bash
uv sync
```

이 명령어로 아래 패키지가 자동 설치됨:
- `tensorflow==2.21.0` - 캡차 인식 모델
- `captchacracker==0.0.7` - 캡차 크래커
- `pyautogui==0.9.54` - 마우스/키보드 제어
- `pyscreenshot==3.1` - 화면 캡처
- `pillow>=12.1.1` - 이미지 처리
- `numpy>=2.4.4`

### 5. CaptchaCracker 패치 (필수)

```bash
uv run python patch_captcha.py
```

CaptchaCracker 0.0.7이 TF 2.5 기준이라 TF 2.21에서 호환 안 되는 부분을 자동으로 패치함.

패치 내용:
1. `layers.experimental.preprocessing.StringLookup` -> `layers.StringLookup`
2. `tf.data.experimental.AUTOTUNE` -> `tf.data.AUTOTUNE`
3. `model.get_layer(name="image").input` -> `model.input[0]` (Keras 3 호환)

### 6. 실행 전 설정

`화면33_run.py`의 `main()` 함수에서 아래 값을 환경에 맞게 수정:

```python
weeks = 6              # 예약 주차
login_x = 820          # 로그인 버튼 X 좌표
login_y = 430          # 로그인 버튼 Y 좌표
date_x = 860           # 날짜 X 좌표
date_y = 460           # 날짜 Y 좌표
start_time = datetime.datetime(2026, 4, 20, 6, 0, 0)  # 매크로 시작 시간
```

> 파일 경로가 `D:/Macro/`로 하드코딩되어 있음. 다른 경로 사용 시 `MacroConfig` 클래스 수정 필요.

### 7. 실행

```bash
uv run python 화면33_run.py
```

## 프로젝트 구조

```
Macro/
├── 화면33_run.py          # 메인 매크로 (화면비율 33% 전용)
├── patch_captcha.py       # CaptchaCracker TF 호환 패치 스크립트
├── get_samples.py         # 캡차 샘플 수집 스크립트
├── pyproject.toml         # 의존성 정의
├── uv.lock                # 의존성 잠금 파일
├── weights33/             # 캡차 인식 모델 가중치
├── sample33/              # 캡차 학습 샘플 이미지
├── ujang/                 # 우장 관련 스크립트
│   ├── 우장_get_samples.py
│   └── 우장_화면50_autonum.py
├── UJ_sample50/           # 우장 캡차 샘플
└── 문자인증/               # 화면비율 25% 5주용 스크립트
```

## 주의사항

- `PAUSE = 0.03` 이하로 내리면 오류 발생 가능 (0.02에서 문제 확인됨)
- `target33/` 폴더는 런타임에 자동 생성됨 (git에 포함 안 됨)
- 좌표값은 모니터 해상도와 브라우저 줌 비율에 따라 달라지므로 반드시 테스트 후 조정

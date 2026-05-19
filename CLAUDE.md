# Macro 프로젝트

예약 자동화 매크로. pyautogui로 마우스/키보드 제어, CaptchaCracker(TensorFlow)로 캡차 인식.

## 새 PC 셋업

```bash
# 1. Python 3.12 설치 (https://www.python.org)
# 2. uv 설치
pip install uv

# 3. 의존성 설치
uv sync

# 4. CaptchaCracker TF 2.21 호환 패치 (필수)
uv run python patch_captcha.py

# 5. 실행
uv run python 화면33_run.py
```

## 프로젝트 구조

- `화면33_run.py` - 메인 매크로 (화면비율 33% 전용)
- `patch_captcha.py` - CaptchaCracker TF 호환 패치 스크립트
- `weights33/` - 캡차 인식 모델 가중치
- `sample33/` - 캡차 학습 샘플 이미지
- `target33/` - 캡차 캡처 이미지 (런타임 생성)
- `ujang/` - 우장 관련 스크립트
- `UJ_sample50/`, `UJ_target50/` - 우장 캡차 데이터

## 실행 전 확인사항

- `화면33_run.py`의 `main()` 함수에서 좌표, 날짜, weeks 값을 실행 환경에 맞게 수정
- 파일 경로가 `D:/Macro/`로 하드코딩됨 - 다른 경로 사용 시 `MacroConfig` 수정 필요
- `PAUSE = 0.03` 이하로 내리면 오류 발생 가능 (0.02에서 문제 확인됨)

## CaptchaCracker 패치 내용

CaptchaCracker 0.0.7은 TF 2.5 기준으로 작성되어 TF 2.21에서 3가지 호환성 문제 발생:

1. `layers.experimental.preprocessing.StringLookup` -> `layers.StringLookup`
2. `tf.data.experimental.AUTOTUNE` -> `tf.data.AUTOTUNE`
3. `model.get_layer(name="image").input` -> `model.input[0]` (Keras 3 호환)

`patch_captcha.py`가 이 3가지를 자동 패치함.

"""CaptchaCracker 패키지를 TF 2.21+ 호환되도록 패치하는 스크립트.

uv sync 후 반드시 실행:
    uv run python patch_captcha.py
"""

import os

def patch():
    # CaptchaCracker 패키지 위치를 직접 찾기
    import CaptchaCracker
    core_path = os.path.join(os.path.dirname(CaptchaCracker.__file__), "core.py")

    if not os.path.exists(core_path):
        print(f"ERROR: {core_path} 파일을 찾을 수 없습니다.")
        return False

    with open(core_path, "r", encoding="utf-8") as f:
        code = f.read()

    original = code

    # 1. layers.experimental.preprocessing.StringLookup -> layers.StringLookup
    code = code.replace(
        "layers.experimental.preprocessing.StringLookup",
        "layers.StringLookup",
    )

    # 2. tf.data.experimental.AUTOTUNE -> tf.data.AUTOTUNE
    code = code.replace(
        "tf.data.experimental.AUTOTUNE",
        "tf.data.AUTOTUNE",
    )

    # 3. prediction_model input 호환성
    code = code.replace(
        "self.model.get_layer(name=\"image\").input, self.model.get_layer(name=\"dense2\").output",
        "inputs=self.model.input[0], outputs=self.model.get_layer(name=\"dense2\").output",
    )

    if code == original:
        print("이미 패치 적용됨. 변경 없음.")
        return True

    with open(core_path, "w", encoding="utf-8") as f:
        f.write(code)

    print(f"패치 완료: {core_path}")
    return True


if __name__ == "__main__":
    patch()

#!/usr/bin/env python3
import urllib.request
import urllib.parse
import json
import os

API_KEY = "9355ad309faa45a7b92d6418ae73d103.YJ54IU8YeMgnPlZq"
API_URL = "https://open.bigmodel.cn/api/paas/v4/images/generations"

IMAGE_DIR = "/Users/matinee/study_space/plants/images"

prompts = {
    "caladium": "手绘彩叶芋，叶片心形，彩色斑纹，绯红与翠绿交织，精致写实水彩，白色背景",
    "orchid": "手绘蝴蝶兰，线条优雅，唇瓣斑斓，洁白花瓣如蝶，水彩写实风格，白色背景",
    "pothos": "手绘绿萝，心形叶片，翠绿藤蔓，自然垂坠，水彩写实风格，白色背景",
    "monstera": "手绘龟背竹，大叶裂刻，翠绿欲滴，热带风情，写实水彩，白色背景",
    "jasmine": "手绘茉莉花，洁白小花，清香四溢，卵形叶片，写实水彩，白色背景",
    "starcactus": "手绘星兜仙人掌，灰绿球体，白色绒毛点，五角星形，精致微距质感",
    "loquat": "手绘枇杷树，叶片椭圆形，深绿革质，锯齿分明，嫩绿新芽，写实水彩，白色背景",
    "ginkgo": "手绘银杏，叶片扇形，浅绿到金黄渐变，脉络清晰，写实水彩，白色背景",
    "maple": "手绘红枫，掌状叶片，火红与橙红渐变，绚丽夺目，写实水彩，白色背景",
    "fern": "手绘蕨类植物，羽状复叶，嫩绿蜷曲，精致细腻，写实水彩，白色背景",
    "plant": "手绘室内绿植盆栽，茂盛青翠，简约花盆，自然窗光，写实水彩风格",
    "flower": "手绘粉色花朵特写，重瓣绽放，娇艳欲滴，精致花瓣纹理，写实水彩",
    "cactus": "手绘仙人掌盆栽，圆润翠绿，刺座密布，精致写实风格，白色背景",
}

def generate_image(name, prompt):
    """Generate image using GLM API"""
    print(f"Generating {name}...")

    data = json.dumps({
        "model": "cogview-3",
        "prompt": prompt,
        "size": "1024x1024",
        "n": 1
    }).encode('utf-8')

    req = urllib.request.Request(
        API_URL,
        data=data,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode('utf-8'))
            image_url = result["data"][0]["url"]

            # Download image
            img_req = urllib.request.Request(image_url)
            with urllib.request.urlopen(img_req, timeout=60) as img_response:
                img_data = img_response.read()
                output_path = os.path.join(IMAGE_DIR, f"{name}.png")
                with open(output_path, "wb") as f:
                    f.write(img_data)
                print(f"  Saved: {output_path}")
                return True
    except Exception as e:
        print(f"  Error: {e}")
        return False

# Generate all images
for name, prompt in prompts.items():
    generate_image(name, prompt)

print("\nDone!")
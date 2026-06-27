import os
import io
import time
from PIL import Image
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ultralytics import YOLO

MODEL_PATH = "runs/classify/train/weights/best.pt"  
HTML_FILE_NAME = "website.html"
WEBSITE_URL = f"file://{os.path.abspath(os.path.join('website', HTML_FILE_NAME))}"
TOTAL_ROUNDS = 5

def map_class_name(predicted_name):
  
    mapping = {
        'bicycle': 'Bicycle',
        'bridge': 'Bridge',
        'bus': 'Bus',
        'car': 'Car',
        'hydrant': 'Hydrant',
        'stair': 'Stair',
        'traffic light': 'Tlight', 
        'traffic_light': 'Tlight', 
        'crosswalk': 'Cross',
        'cross': 'Cross',
    }
    
    pred_lower = predicted_name.strip().lower()
    pred_normalized = pred_lower.replace(" ", "_")
    
    if pred_lower in mapping:
        return mapping[pred_lower]
    elif pred_normalized in mapping:
        return mapping[pred_normalized]
    
    return predicted_name.capitalize()

def solve_single_round(driver, model, round_number):
    print(f"\n--- [Round {round_number} of {TOTAL_ROUNDS}] ---")

    target_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '#targetName'))
    )
    target_name = target_element.text.strip()
    print(f"[+] Target Prompt: {target_name}")

    tiles = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, 'tile'))
    )

    for index, tile in enumerate(tiles):
        tile_png_bytes = tile.screenshot_as_png
        
        tile_image = Image.open(io.BytesIO(tile_png_bytes)).convert("RGB")

        results = model(tile_image, verbose=False)
        
        probs = results[0].probs
        predicted_class_id = probs.top1
        predicted_class_raw = model.names[predicted_class_id]

        mapped_class_name = map_class_name(predicted_class_raw)
        print(f" -> Tile {index + 1}: Predicted: '{mapped_class_name}' (Raw: '{predicted_class_raw}')")

        if mapped_class_name.lower() == target_name.lower():
            print(f"    [!] Clicked on Tile {index + 1}!")
            tile.click()
            time.sleep(0.2)  

    print("[+] Submitting answer...")
    check_btn = driver.find_element(By.CSS_SELECTOR, '#checkBtn')
    check_btn.click()
    time.sleep(1) 

    status_text = driver.find_element(By.CSS_SELECTOR, '#status').text
    print(f"[Result]: {status_text}")


def main():
    print(f"[+] Loading custom YOLO model from: {MODEL_PATH}")
    if not os.path.exists(MODEL_PATH):
        print(f"[!] Error: Model file not found at {MODEL_PATH}")
        return
        
    model = YOLO(MODEL_PATH)

    print("[+] Launching browser...")
    driver = webdriver.Chrome()

    try:
        print(f"[+] Loading URL: {WEBSITE_URL}")
        driver.get(WEBSITE_URL)

        for round_idx in range(1, TOTAL_ROUNDS + 1):
            solve_single_round(driver, model, round_idx)

            if round_idx < TOTAL_ROUNDS:
                print("[+] Resetting CAPTCHA for the next round...")
                reset_btn = driver.find_element(By.CSS_SELECTOR, '#resetBtn')
                reset_btn.click()
                time.sleep(1.5)

        wins = driver.find_element(By.CSS_SELECTOR, '#wins').text
        losses = driver.find_element(By.CSS_SELECTOR, '#losses').text

        print("\n================ FINAL REPORT ================")
        print(f"Total Rounds Attempted: {TOTAL_ROUNDS}")
        print(f"Successful Solves (Wins): {wins}")
        print(f"Failed Solves (Losses): {losses}")

    except Exception as e:
        print(f"[!] Error in pipeline: {e}")

    finally:
        input("\nPress Enter to close browser and exit...")
        if driver:
            driver.quit()

if __name__ == "__main__":
    main()
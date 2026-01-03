from wall_segmentation import segment_wall
from color_matching import hex_to_lab, recommend_shades
from apply_paint import apply_paint
from inspiration_map import INSPIRATION_COLORS
import cv2

def user_menu():
    print("\nChoose Color Family:")
    print("1. warm\n2. cool\n3. neutral\n4. bold")
    family_input = input("Enter choice: ").strip().lower()
    family_map = {"1":"warm","2":"cool","3":"neutral","4":"bold"}
    color_family = family_map.get(family_input, "warm")

    print("\nChoose Mood:")
    print("1. calm\n2. vibrant\n3. natural\n4. luxury")
    mood_input = input("Enter choice: ").strip().lower()
    mood_map = {"1":"calm","2":"vibrant","3":"natural","4":"luxury"}
    mood = mood_map.get(mood_input,"calm")

    print("\nChoose Inspiration Theme:")
    for i,key in enumerate(INSPIRATION_COLORS.keys(),1):
        print(f"{i}. {key}")
    idx = int(input("Enter choice number: ")) - 1
    inspiration = list(INSPIRATION_COLORS.keys())[idx]

    return color_family, mood, inspiration

def main():
    color_family, mood, inspiration = user_menu()

    # Convert inspiration HEX -> LAB
    inspiration_labs = [hex_to_lab(h) for h in INSPIRATION_COLORS[inspiration]]

    # Segment wall
    img_path = r"C:\Users\Gowri Shankar\Downloads\Kambaa\Task 3\room.jpg"
    img, wall_mask = segment_wall(img_path)

    # Recommend shades
    recommended = recommend_shades(inspiration_labs, color_family, mood)

    print("\nTop Recommended Shades:")
    for r in recommended:
        print(r)

    # Apply paint to wall & save images
    for name, hex_code, score in recommended:
        painted = apply_paint(img, wall_mask, hex_code)
        safe_name = name.replace(" ","_")
        cv2.imwrite(f"output_{safe_name}.jpg", painted)

if __name__ == "__main__":
    main()


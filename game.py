import sys
sys.stdout.reconfigure(encoding='utf-8')

# Mini Project 01: NOVA Extreme Brain-Melt & Lie Detector (3-Level Game)

print("=======================================================")
print("   👑 NOVA LABS: THE EXTREME BRAIN-MELT TEST 👑        ")
print("=======================================================")
print("⚠️  Warning: 90% of people fail Level 1. Do not use AI!\n")

player_name = input("Enter your nickname to enter the trap: ")
score = 0

titles = {
    3: "👑 Certified Evil Genius (Even ChatGPT Is Scared of You)",
    2: "⚡ Part-Time Genius, Full-Time Overthinker",
    1: "🪫 Single Brain Cell Survivor (Running on 2% Battery)",
    0: "🥔 Certified Potato (Please Return Your Brain to the Store)"
}

# --- LEVEL 1: The Deadly Logic Trap ---
print("\n--- [ LEVEL 1: THE MURDER MANSION TRAP 🕯️ ] ---")
print("You enter a dark room with NO electricity.")
print("You have ONE matchstick, a candle, an oil lamp, and a gas heater.")
ans1 = input("What do you light FIRST? (candle / lamp / heater / match): ").strip().lower()

if ans1 == "match" or ans1 == "matchstick":
    score += 1
    print("✅ PASS! Big brain! Obviously you have to light the MATCH first, genius.")
else:
    print("❌ BUSTED! How will you light the", ans1, "without lighting the MATCH first?! Brain.exe crashed.")

# --- LEVEL 2: The Math & Reading Illusion ---
print("\n--- [ LEVEL 2: THE DOCTOR'S PILL TRAP 💊 ] ---")
print("Your doctor gives you 3 pills and says: 'Take one pill every 30 minutes.'")
ans2 = input("How many MINUTES will it take to finish all 3 pills? (type a number): ").strip()

if ans2 == "60":
    score += 1
    print("✅ PASS! Respect! Pill 1 at 0 min, Pill 2 at 30 min, Pill 3 at 60 min. You survived!")
else:
    print("❌ BUSTED! Wrong! You take Pill 1 right now (0 min), 2nd at 30, 3rd at 60. Not 90!")

# --- LEVEL 3: The Impossible Family Riddle ---
print("\n--- [ LEVEL 3: THE FAMILY TREE NIGHTMARE 🖼️ ] ---")
print("A man looks at a photo and says:")
print("'Brothers and sisters I have none, but that man's father is my father's son.'")
ans3 = input("Who is in the photo? (father / son / himself / uncle): ").strip().lower()

if ans3 == "son" or ans3 == "his son":
    score += 1
    print("✅ PASS! LEGENDARY! 'My father's son' is HIMSELF, so he is looking at his SON!")
else:
    print("❌ BUSTED! Rip! 'My father's son' = HIMSELF. So he is the father of the guy in the photo (his SON)!")

# --- FINAL RESULT & SAVAGE TITLE ---
print("\n=======================================================")
print("🧠 OFFICIAL BRAIN AUTOPSY FOR:", player_name.upper())
print("=======================================================")
print("🎯 Final IQ Survival Score:", score, "/ 3")
print("🏆 Your Official Title:", titles[score])
print("=======================================================")

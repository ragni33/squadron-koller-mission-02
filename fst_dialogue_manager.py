"""Simulate the Squadron Koller dialogue protocol using only the standard library."""

import argparse
import random
import re


NOISE_TOKENS = (
    "Banana", "Labyrinth", "Quantum", "Midnight", "Velocity", "Green", "Cosmological",
)
DISCLOSURE = "Automated FST simulator. Bracketed tokens are simulated channel noise."
WAKE = re.compile(r"\b(?:wake|system)\b", re.IGNORECASE)
DESTINATION = re.compile(
    r"\b(?:to|destination|for)\s+(?P<value>[a-zA-Z]+(?:[ \t]+[a-zA-Z]+)*)",
    re.IGNORECASE,
)
DESTINATION_END = re.compile(
    r"\s+(?:(?:at|using|with|and)\s+)?(?:warp|speed|code|clearance)\b",
    re.IGNORECASE,
)
SPEED = re.compile(r"\b(?:warp|speed)\s+([0-9]+)\b", re.IGNORECASE)
CLEARANCE = re.compile(r"\b(?:code|clearance)\s+([A-Z0-9]+)\b", re.IGNORECASE)
YES = re.compile(r"yes[.!]?", re.IGNORECASE)
NO = re.compile(r"no\b", re.IGNORECASE)
DEMO_TURNS = (
    "System wake up.",
    "Destination Sirius B",
    "Warp 5",
    "Code ALPHA",
    "No wait, change destination to Mars.",
    "Destination Mars",
    "Speed Banana",
    "Warp 7",
    "Code OMEGA",
    "Yes",
)


class FSTDialogueManager:
    """Track navigation slots and apply the simulated channel to each reply."""

    def __init__(self, seed=None):
        self.state = "INIT"
        self.slot_memory = dict.fromkeys(("destination", "speed", "clearance_code"))
        self.random = random.Random(seed)

    def apply_noisy_channel(self, text):
        words = text.split()[:6]
        words.append(f"[NOISE:{self.random.choice(NOISE_TOKENS)}]")
        return " ".join(words)

    def extract_slots(self, text):
        destination = DESTINATION.search(text)
        if destination:
            value = DESTINATION_END.split(destination.group("value"), maxsplit=1)[0]
            self.slot_memory["destination"] = " ".join(value.split())
        speed = SPEED.search(text)
        if speed:
            self.slot_memory["speed"] = speed.group(1)
        clearance = CLEARANCE.search(text)
        if clearance:
            self.slot_memory["clearance_code"] = clearance.group(1).upper()

    def check_slots(self):
        missing = [key for key, value in self.slot_memory.items() if value is None]
        if missing:
            return f"Missing parameters: {', '.join(missing)}."
        self.state = "CONFIRMATION"
        destination = self.slot_memory["destination"].replace(" ", "_")
        speed = self.slot_memory["speed"]
        clearance = self.slot_memory["clearance_code"]
        return f"Confirm {destination} W{speed} C{clearance}?"

    def process_input(self, user_input):
        user_input = user_input.strip()
        if self.state == "INIT":
            if WAKE.search(user_input):
                self.state = "GREETING"
                reply = "System awake. Please state destination."
            else:
                reply = "System idle. Awaiting wake word."
        elif self.state in {"GREETING", "COLLECT_SLOTS"}:
            self.state = "COLLECT_SLOTS"
            self.extract_slots(user_input)
            reply = self.check_slots()
        elif self.state == "CONFIRMATION":
            if YES.fullmatch(user_input):
                self.state = "TERMINAL"
                reply = "Confirmed. Simulated jump complete."
            elif NO.match(user_input):
                self.slot_memory = dict.fromkeys(self.slot_memory)
                self.state = "COLLECT_SLOTS"
                reply = "Slots cleared. State destination, speed, code."
            else:
                reply = "Please confirm with yes or no."
        elif self.state == "TERMINAL":
            reply = "Simulation session terminated."
        else:
            self.slot_memory = dict.fromkeys(self.slot_memory)
            self.state = "INIT"
            reply = "Fallback. Session reset."
        return self.apply_noisy_channel(reply)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42, help="Random seed for the transcript")
    args = parser.parse_args()
    manager = FSTDialogueManager(seed=args.seed)

    print(DISCLOSURE)
    print(f"NOISY INTERROGATION TRANSCRIPT (seed={args.seed})")
    for number, user_input in enumerate(DEMO_TURNS, start=1):
        reply = manager.process_input(user_input)
        print(f"Turn {number:02d} | User: {user_input}")
        print(f"Turn {number:02d} | System [{manager.state}]: {reply}")
        print()


if __name__ == "__main__":
    main()

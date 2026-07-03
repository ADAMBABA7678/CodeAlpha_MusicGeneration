import numpy as np
from midiutil import MIDIFile
import random
import os

# Define notes
notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
note_to_midi = {
    'C': 60, 'D': 62, 'E': 64, 'F': 65,
    'G': 67, 'A': 69, 'B': 71
}

# Generate random music sequence
def generate_music(num_notes=50):
    sequence = []
    for _ in range(num_notes):
        note = random.choice(notes)
        duration = random.choice([0.5, 1, 1.5, 2])
        velocity = random.randint(60, 100)
        sequence.append((note, duration, velocity))
    return sequence

# Save music as MIDI file
def save_midi(sequence, filename="generated_music.mid"):
    midi = MIDIFile(1)
    track = 0
    channel = 0
    tempo = 120
    midi.addTempo(track, 0, tempo)

    time = 0
    for note, duration, velocity in sequence:
        pitch = note_to_midi[note]
        midi.addNote(track, channel, pitch, time, duration, velocity)
        time += duration

    with open(filename, "wb") as f:
        midi.writeFile(f)
    print(f"Music saved as {filename}")

# Train simple LSTM-like pattern
def train_model(sequences):
    print("Training model on music sequences...")
    patterns = {}
    for i in range(len(sequences) - 1):
        current = sequences[i][0]
        next_note = sequences[i + 1][0]
        if current not in patterns:
            patterns[current] = []
        patterns[current].append(next_note)
    print("Training complete!")
    return patterns

# Generate music using trained patterns
def generate_from_model(patterns, num_notes=50):
    sequence = []
    current_note = random.choice(notes)
    for _ in range(num_notes):
        duration = random.choice([0.5, 1, 1.5, 2])
        velocity = random.randint(60, 100)
        sequence.append((current_note, duration, velocity))
        if current_note in patterns:
            current_note = random.choice(patterns[current_note])
        else:
            current_note = random.choice(notes)
    return sequence

# Main
print("=== AI Music Generation - CodeAlpha ===")
print("Generating training data...")
training_sequence = generate_music(100)

print("Training AI model...")
patterns = train_model(training_sequence)

print("Generating new music...")
generated_sequence = generate_from_model(patterns, 50)

print("Saving music...")
save_midi(generated_sequence, "generated_music.mid")

print("\n✅ Music Generation Complete!")
print("File saved as: generated_music.mid")
print("Open the file with any media player to listen!")
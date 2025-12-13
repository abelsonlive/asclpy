"""
Example showing how asclpy can integrate with midi-utils format.

Demonstrates generating MIDI_TO_FREQ style dictionaries from custom tunings.
"""

import asclpy


def main():
    print("=" * 70)
    print("Integration Example: asclpy → midi-utils format")
    print("=" * 70)

    # Load a tuning
    tuning = asclpy.load_tuning("12_tet_edo")

    # Get MIDI-to-freq mapping (similar to midi-utils MIDI_TO_FREQ)
    MIDI_TO_FREQ = tuning.get_midi_to_freq_dict()

    print(f"\nGenerated MIDI_TO_FREQ dictionary with {len(MIDI_TO_FREQ)} entries")
    print("\nSample entries (similar to midi-utils format):")
    print("MIDI_TO_FREQ = {")
    for midi_num in [0, 21, 60, 69, 127]:
        print(f"    {midi_num}: {MIDI_TO_FREQ[midi_num]:.6f},")
    print("    ...\n}")

    # Show how to use it like midi-utils
    print("\n" + "=" * 70)
    print("Usage (compatible with midi-utils pattern)")
    print("=" * 70)

    def midi_to_freq(midi_note_num: int) -> float:
        """Convert MIDI note to frequency in Hz (midi-utils style)."""
        try:
            return MIDI_TO_FREQ[midi_note_num]
        except KeyError:
            raise ValueError(f"Invalid midi note num: {midi_note_num}")

    print("\nUsing custom midi_to_freq function:")
    test_notes = [60, 64, 67, 72]  # C-E-G-C chord
    for note in test_notes:
        freq = midi_to_freq(note)
        print(f"  midi_to_freq({note}) = {freq:.2f} Hz")

    # Compare with different tunings
    print("\n" + "=" * 70)
    print("Comparing tunings (MIDI note 60)")
    print("=" * 70)

    tuning_names = [
        "12_tet_edo",
        "19_edo",
        "31_edo",
        "helmholtz_temperament",
        "bohlen_pierce",
    ]

    print("\n{:<35} {:>12}".format("Tuning", "Freq (Hz)"))
    print("-" * 50)

    for name in tuning_names:
        try:
            t = asclpy.load_tuning(name)
            freq = t.midi_to_freq(60)
            print("{:<35} {:>12.2f}".format(name, freq))
        except KeyError:
            pass

    print("\n✓ Integration example complete!")


if __name__ == "__main__":
    main()

"""
Example usage of asclpy library for parsing .ascl tuning files.
"""

import asclpy


def main():
    print("=" * 70)
    print("asclpy - Ableton Scala Tuning File Parser")
    print("=" * 70)

    # Show available tunings
    tunings = asclpy.list_tunings()
    print(f"\nTotal tunings available: {len(tunings)}\n")

    # Show some categories
    print("Sample tunings by category:\n")

    edo_tunings = [t for t in tunings if "edo" in t][:5]
    print(f"EDO (Equal Division of Octave): {', '.join(edo_tunings)}")

    historical = [t for t in tunings if "temperament" in t or "meantone" in t][:5]
    print(f"Historical: {', '.join(historical)}")

    arabic = [t for t in tunings if "bayati" in t or "rast" in t or "hijaz" in t][:5]
    print(f"Arabic Maqam: {', '.join(arabic)}")

    # Demonstrate different tuning systems
    print("\n" + "=" * 70)
    print("Comparing MIDI Note 60 (C4) across tuning systems")
    print("=" * 70 + "\n")

    tuning_examples = [
        ("12_tet_edo", "12-Tone Equal Temperament (standard)"),
        ("bohlen_pierce", "Bohlen-Pierce (non-octave scale)"),
        ("helmholtz_temperament", "Helmholtz Historical Temperament"),
        ("19_edo", "19-EDO Microtonal"),
        ("rast_1_egypt_mid_20th", "Arabic Rast Maqam"),
    ]

    for tuning_name, description in tuning_examples:
        try:
            tuning = asclpy.load_tuning(tuning_name)
            freq = tuning.midi_to_freq(60)
            print(f"{description:45} {freq:8.2f} Hz")
        except KeyError:
            print(f"{description:45} [not available]")

    # Show detailed info for one tuning
    print("\n" + "=" * 70)
    print("Detailed information: 12-TET")
    print("=" * 70 + "\n")

    tet = asclpy.load_tuning("12_tet_edo")
    print(f"Description: {tet.description[:80]}...")
    print(f"Notes per octave: {tet.notes_per_octave}")
    print(f"Octave size: {tet.octave_cents} cents")
    print(
        f"Reference: A{tet.reference_octave} (index {tet.reference_index}) = {tet.reference_frequency} Hz"
    )

    print("\nMIDI to Frequency mapping (sample):")
    for midi_num in [60, 64, 67, 69, 72]:  # C4, E4, G4, A4, C5
        freq = tet.midi_to_freq(midi_num)
        print(f"  MIDI {midi_num:3d}: {freq:8.2f} Hz")

    # Show how to get full MIDI-to-freq dict
    print("\n" + "=" * 70)
    print("Generating complete MIDI-to-frequency lookup")
    print("=" * 70 + "\n")

    midi_to_freq = tet.get_midi_to_freq_dict()
    print(f"Generated lookup for {len(midi_to_freq)} MIDI notes (0-127)")
    print(f"Lowest note (MIDI 0): {midi_to_freq[0]:.2f} Hz")
    print(f"Highest note (MIDI 127): {midi_to_freq[127]:.2f} Hz")

    # Parse a custom file
    print("\n" + "=" * 70)
    print("Loading custom tuning file")
    print("=" * 70 + "\n")

    # Show how to parse a custom file (using one from the bundled tunings)
    from pathlib import Path

    tunings_dir = Path(__file__).parent.parent / "tunings"
    custom_file = tunings_dir / "EDO" / "7-EDO.ascl"

    if custom_file.exists():
        custom_tuning = asclpy.load_tuning(str(custom_file))
        print(f"Loaded: {custom_file.name}")
        print(f"Description: {custom_tuning.description[:80]}...")
        print(f"Notes per octave: {custom_tuning.notes_per_octave}")
        print(f"MIDI 60 frequency: {custom_tuning.midi_to_freq(60):.2f} Hz")

    print("\n✓ Example complete!")


if __name__ == "__main__":
    main()

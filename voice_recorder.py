import sounddevice as sd
from scipy.io.wavfile import write
from datetime import datetime
import argparse
import os
import sys


def main():
    parser = argparse.ArgumentParser(
        description="Simple CLI-based Voice Recorder in Python"
    )

    parser.add_argument(
        "--duration",
        type=int,
        required=True,
        help="Recording duration in seconds"
    )

    parser.add_argument(
        "--samplerate",
        type=int,
        default=44100,
        help="Sample rate (default: 44100)"
    )

    parser.add_argument(
        "--channels",
        type=int,
        choices=[1, 2],
        default=2,
        help="Number of audio channels: 1=mono, 2=stereo"
    )

    args = parser.parse_args()

    if args.duration <= 0:
        print("Error: duration must be greater than 0 seconds.")
        sys.exit(1)

    os.makedirs("recordings", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"recordings/recording_{timestamp}.wav"

    print("Recording started...")
    try:
        audio_data = sd.rec(
            int(args.duration * args.samplerate),
            samplerate=args.samplerate,
            channels=args.channels
        )
        sd.wait()

        write(output_file, args.samplerate, audio_data)
        print(f"Recording finished. File saved as: {output_file}")

    except Exception as e:
        print("An error occurred while recording audio:")
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()


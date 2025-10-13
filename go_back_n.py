import random
import time

def go_back_n_arq(total_frames=10, window_size=4, loss_probability=0.2, timeout=2):
    """
    Simulates Go-Back-N ARQ protocol.
    total_frames: total number of frames to send
    window_size: number of frames that can be sent before needing ACKs
    loss_probability: chance of frame or ack being lost
    timeout: seconds before retransmission
    """

    base = 0            # first frame in window
    next_frame = 0      # next frame to send
    acked = [False] * total_frames

    while base < total_frames:
        # Send frames within window
        while next_frame < base + window_size and next_frame < total_frames:
            print(f"Sending Frame {next_frame}")
            if random.random() < loss_probability:
                print(f"❌ Frame {next_frame} lost in transmission!")
            else:
                print(f"✅ Frame {next_frame} sent successfully.")
            next_frame += 1

        # Simulate ACK reception
        print("Waiting for ACKs...")
        time.sleep(timeout)

        # Randomly decide if ACKs are lost or delayed
        if random.random() < loss_probability:
            print(f"ACK lost! Timeout. Retransmitting window starting from Frame {base}\n")
            next_frame = base  # retransmit from base
            continue

        # ACK received for current base
        print(f"ACK received for Frame {base}")
        acked[base] = True
        base += 1
        print(f"Sliding window → base: {base}, next_frame: {next_frame}\n")

    print("✅ All frames sent and acknowledged successfully!")

if __name__ == "__main__":
    go_back_n_arq(total_frames=8, window_size=3, loss_probability=0.25, timeout=2)

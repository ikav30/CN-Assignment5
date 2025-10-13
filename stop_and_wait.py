import random
import time

def stop_and_wait_arq(total_frames=5, loss_probability=0.3, timeout=2):
    """
    Simulates Stop and Wait ARQ protocol.
    total_frames: total number of frames to send
    loss_probability: chance of frame or ack being lost
    timeout: time (seconds) before retransmission
    """
    frame_id = 0

    while frame_id < total_frames:
        print(f"Sending Frame {frame_id}")

        # Simulate random frame loss
        if random.random() < loss_probability:
            print(f"Frame {frame_id} lost. Waiting for timeout...")
            time.sleep(timeout)
            print(f"Timeout! Retransmitting Frame {frame_id}...\n")
            continue

        print(f"Frame {frame_id} received successfully. Waiting for ACK...")

        # Simulate random ACK loss
        if random.random() < loss_probability:
            print(f"ACK {frame_id} lost. Sender will timeout and retransmit.\n")
            time.sleep(timeout)
            continue

        print(f"ACK {frame_id} received.\n")
        frame_id += 1  # move to next frame

    print("All frames sent and acknowledged successfully!")

if __name__ == "__main__":
    stop_and_wait_arq(total_frames=6, loss_probability=0.25, timeout=2)

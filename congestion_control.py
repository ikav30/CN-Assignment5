import random
import matplotlib.pyplot as plt

def tcp_congestion_control(total_rounds=30, loss_probability=0.2):
    """
    Simulates TCP Congestion Control (Slow Start + Congestion Avoidance)
    total_rounds: number of transmission rounds
    loss_probability: chance of packet loss in each round
    """
    cwnd = 1               # congestion window size
    ssthresh = 8           # slow start threshold
    cwnd_values = []

    for round_num in range(1, total_rounds + 1):
        print(f"Round {round_num}: cwnd = {cwnd:.2f}")

        # simulate random packet loss
        if random.random() < loss_probability:
            print("❌ Packet loss detected! Entering congestion avoidance...\n")
            ssthresh = max(cwnd / 2, 1)
            cwnd = 1  # reset to 1 (slow start)
        else:
            # slow start phase
            if cwnd < ssthresh:
                cwnd *= 2
            else:
                cwnd += 1  # congestion avoidance (linear growth)
        
        cwnd_values.append(cwnd)

    # plot the results
    plt.figure(figsize=(8, 4))
    plt.plot(range(1, total_rounds + 1), cwnd_values, marker='o')
    plt.title("TCP Congestion Control Simulation")
    plt.xlabel("Transmission Round")
    plt.ylabel("Congestion Window (cwnd)")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    tcp_congestion_control(total_rounds=25, loss_probability=0.2)

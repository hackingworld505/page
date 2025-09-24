

import os, sys, time, random

# ===== colors =====
R = '\033[1;31m'; G = '\033[1;32m'; Y = '\033[1;33m'
B = '\033[1;34m'; C = '\033[1;36m'; M = '\033[1;35m'
W = '\033[1;37m'; RESET = '\033[0m'

def clear():
    os.system('clear' if os.name != 'nt' else 'cls')

def typewrite(text, delay=0.006):
    for ch in text:
        sys.stdout.write(ch); sys.stdout.flush(); time.sleep(delay)
    print()

def spinner(title, secs=2.0):
    frames = ['|','/','-','\\']
    sys.stdout.write(Y + title + " ")
    t0 = time.time(); i = 0
    while time.time() - t0 < secs:
        sys.stdout.write(frames[i % 4]); sys.stdout.flush()
        time.sleep(0.11)
        sys.stdout.write('\b'); i += 1
    print(G + " ✓" + RESET)

def progress_bar(title, width=40, duration=2.0):
    sys.stdout.write(C + title + "\n")
    steps = max(1, int(duration / 0.04))
    for i in range(steps + 1):
        filled = int(i / steps * width)
        bar = "█" * filled + "░" * (width - filled)
        percent = int(i / steps * 100)
        sys.stdout.write(M + f"[{bar}] {percent:3d}%\r" + RESET)
        sys.stdout.flush()
        time.sleep(0.04)
    print()

def neon_banner():
    clear()
    lines = [
        f"{M}███████╗ █████╗  ██████╗██╗  ██╗██╗███╗   ██╗",
        f"{C}██╔════╝██╔══██╗██╔════╝██║  ██║██║████╗  ██║",
        f"{B}█████╗  ███████║██║     ███████║██║██╔██╗ ██║",
        f"{G}██╔══╝  ██╔══██║██║     ██╔══██║██║██║╚██╗██║",
        f"{Y}██║     ██║  ██║╚██████╗██║  ██║██║██║ ╚████║",
        f"{R}╚═╝     ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝{RESET}"
    ]
    for ln in lines:
        print(ln); time.sleep(0.02)
    print(W + "                 H A C K I N G   W O R L D™")
    print(C + "      Facebook Free Follower — NON-ROOT (WORK)" + RESET)
    print(W + "────────────────────────────────────────────────────────\n")

def fake_edge_logs(page, package):
    regions = ["eu-fr","us-ny","ap-sg","in-mum","sa-bhr"]
    evs = [
        "Allocating ghost followers … OK",
        "Routing through ephemeral mesh … OK",
        "Preparing delivery shards … OK",
        "Applying smoothing filters … OK"
    ]
    for ev in evs:
        tag = random.choice(regions)
        token = hex(random.getrandbits(40))
        line = f"[{tag}] {ev}  token={token}  page={page}  pkg={package}"
        typewrite(C + line + RESET, 0.006)
        time.sleep(0.07)

def confetti(lines=3, width=64):
    syms = ['✦','✧','✪','✺','✹','✱','✲']
    cols = [R,G,Y,B,C,M,W]
    for _ in range(lines):
        print("".join(random.choice(cols) + random.choice(syms) + RESET for _ in range(width)))
        time.sleep(0.02)

def save_log(page, followers):
    try:
        os.makedirs("logs", exist_ok=True)
        path = f"logs/fb_follow_prank_{int(time.time())}.log"
        with open(path, "w", encoding="utf-8") as f:
            f.write("HACKING WORLD — FB Free Follower (WORK / NON-ROOT)\n")
            f.write(f"page={page}\nfollowers={followers}\n")
            f.write(f"time={time.ctime()}\n")
        return path
    except Exception:
        return None

def simulate_stream(page, goal):
    total = 0
    bar_len = 44
    batch = random.choice([20,50,100,200])
    print(M + f"\n[*] Streaming ghost-followers to page '{page}' …" + RESET)
    while total < goal:
        step = random.randint(int(batch*0.4), batch)
        total = min(goal, total + step)
        filled = int(total/goal*bar_len)
        bar = G + "█"*filled + RESET + "░"*(bar_len-filled)
        sys.stdout.write(C + f"Delivered: {W}{total:>6}/{goal:<6}  {bar}\r")
        sys.stdout.flush()
        time.sleep(random.uniform(0.04,0.14))
        if random.random() < 0.06:
            sys.stdout.write("\n" + Y + "[!] Minor rate-limit encountered — smoothing traffic\n" + RESET)
            time.sleep(0.5)
        if random.random() < 0.04:
            sys.stdout.write(B + "[i] Rotating visual proxy route … done\n" + RESET)
            time.sleep(0.18)
    print()

def main():
    neon_banner()

    page = input(Y + "[+] Enter Facebook Page ID or URL: " + W).strip()
    if not page:
        print(R + "Page ID/URL required. Exiting." + RESET); time.sleep(0.8); return

    print()
    spinner("[✓] Preparing visual follower mesh", 1.8)
    spinner("[✓] Validating page (visual)", 1.6)
    progress_bar("[#] Establishing visual tunnel", 36, 1.6)

    # package selection
    print(W + "\nSelect Follower Package (visual):" + RESET)
    packages = [("Starter", 500), ("Growth", 2500), ("Boost", 8000), ("Viral", 20000)]
    for i, (n, v) in enumerate(packages, 1):
        print(C + f"[{i}] {n:<8} → ~{v} followers" + RESET)
    choice = input(Y + "Choose (1-4): " + W).strip()
    try:
        idx = max(1, min(4, int(choice)))
    except:
        idx = 2
    package_name, goal = packages[idx-1]

    print(G + f"\n[✓] Selected Package: {package_name} (~{goal} followers)" + RESET)
    time.sleep(0.6)

    # fake backend logs + delivery
    fake_edge_logs(page, package_name)
    progress_bar("[#] Preparing follower stream", 40, 2.0)
    simulate_stream(page, goal)
    progress_bar("[#] Verifying delivery receipts", 28, 1.4)

    # success (visual)
    clear()
    neon_banner()
    confetti(4, 72)
    print(G + "✅ SUCCESS (SIMULATION)" + RESET)
    print(W + f"Approximate followers delivered to page: " + G + f"{goal}" + RESET)
    print(C + "Target Page: " + W + f"{page}" + RESET)
    print(Y + "\nNOTE: This is a WORK/ only —  real followers were added." + RESET)

    log = save_log(page, goal)
    if log:
        print(C + f"\n[log saved] → " + W + f"{log}" + RESET)
    input(W + "\nPress Enter to exit…" + RESET)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(RESET + "\n\nInterrupted by user.\n")
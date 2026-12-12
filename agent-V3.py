# =====================================================
# SMART AGENT V3 - Workload Validation Engineer Agent
# Built by: [YOUR NAME] - Future OpenAI Engineer
# What it does: SENSE -> THINK -> ACT -> VERIFY -> LEARN
# Checks 1,000 GPUs, finds problem, fixes it, learns
# =====================================================

import random
import time

# MEMORY - Agent remembers what worked before
# This is the LEARN part
memory = {}

# =====================================================
# STEP 1: SENSE - Check GPU health
# In OpenAI, this uses real nvidia-smi data
# Here we use random to simulate real GPUs
# =====================================================
def sense_gpu(gpu_id):
    """Check one GPU - returns its health data"""
    gpu = {
        "id": gpu_id,
        "temp": random.randint(55, 105),  # Temperature in Celsius
        "power": random.randint(5, 400),   # Power in Watts
        "memory": random.randint(10, 100), # Memory used %
        "status": "OK"
    }
    return gpu

# =====================================================
# STEP 2: THINK - Find the cause of problem
# This is the SMART part - not just "problem", but WHY
# =====================================================
def think(gpu):
    """Think: What is wrong and WHY?"""
    
    # Check memory first - if memory is full, it's not temp problem
    if gpu["memory"] > 95:
        return "MEMORY_LEAK", "Memory is 95%+ full. Model is leaking memory."
    
    # Check power - if power is very low but temp high, it's power failure
    if gpu["temp"] > 95 and gpu["power"] < 50:
        return "POWER_FAILURE", "Temp high but power low. Power supply failed."
    
    # Check temp - if temp high and power normal, it's cooling problem
    if gpu["temp"] > 95:
        return "COOLING_FAILURE", "Temp 95C+ and power normal. Fan / cooling failed."
    
    # Check temp warm - warning level
    if gpu["temp"] > 85:
        return "OVERHEATING_WARNING", "Temp 85C+. Getting hot, need to cool down."
    
    # Check power low - GPU is not working
    if gpu["power"] < 20:
        return "GPU_DEAD", "Power very low. GPU may be dead or disconnected."
    
    # If nothing wrong
    return "HEALTHY", "GPU is healthy."

# =====================================================
# STEP 3: ACT - Fix the problem
# Agent tries fix based on cause, not random fix
# =====================================================
def act(gpu, cause):
    """Act: Fix the problem based on cause"""
    
    # Use memory - if we fixed this before, do same fix first
    if cause in memory:
        print(f"   [MEMORY] I saw {cause} before. Last time {memory[cause]} worked. Doing that first.")
        return memory[cause]
    
    # Choose fix based on cause
    if cause == "MEMORY_LEAK":
        print(f"   [ACTION] Restarting GPU {gpu['id']} to clear memory leak...")
        return "RESTART_GPU"
    
    if cause == "POWER_FAILURE":
        print(f"   [ACTION] Power failed. Moving work to another GPU and calling engineer...")
        return "MOVE_WORK + CALL_ENGINEER"
    
    if cause == "COOLING_FAILURE":
        print(f"   [ACTION] Cooling failed. Restarting rack fan and reducing load...")
        return "RESTART_RACK_FAN"
    
    if cause == "OVERHEATING_WARNING":
        print(f"   [ACTION] GPU getting hot. Reducing workload to cool down...")
        return "REDUCE_LOAD"
    
    if cause == "GPU_DEAD":
        print(f"   [ACTION] GPU dead. Removing from cluster and moving work...")
        return "REMOVE_GPU + MOVE_WORK"
    
    return "NO_ACTION"

# =====================================================
# STEP 4: VERIFY - Did the fix work?
# Wait 2 seconds, check again
# =====================================================
def verify(gpu_id, cause):
    """Verify: Check if fix worked"""
    print(f"   [VERIFY] Waiting 2 seconds, checking GPU {gpu_id} again...")
    time.sleep(2)
    
    # Simulate new reading after fix
    # 80% chance fix worked
    if random.random() < 0.8:
        new_temp = random.randint(55, 75)
        print(f"   [VERIFY] SUCCESS! GPU {gpu_id} temp now {new_temp}C. Fix worked!")
        return True
    else:
        new_temp = random.randint(95, 105)
        print(f"   [VERIFY] FAILED! GPU {gpu_id} temp still {new_temp}C. Fix did not work. Trying next fix...")
        return False

# =====================================================
# STEP 5: LEARN - Save what worked
# =====================================================
def learn(cause, fix, worked):
    """Learn: Save to memory for next time"""
    if worked:
        memory[cause] = fix
        print(f"   [LEARN] Saved to memory: {cause} -> {fix} works!")
    else:
        print(f"   [LEARN] Saved: {cause} -> {fix} did NOT work. Will try different fix next time.")

# =====================================================
# MAIN AGENT - Runs the full loop
# =====================================================
def run_smart_agent(num_gpus=20):
    print("=" * 60)
    print("SMART AGENT V3 STARTING...")
    print("Checking GPUs for AI Training Cluster")
    print("=" * 60)
    
    healthy = 0
    fixed = 0
    failed = 0
    
    for gpu_id in range(1, num_gpus + 1):
        print(f"\n[GPU {gpu_id}] Checking...")
        
        # 1. SENSE
        gpu = sense_gpu(gpu_id)
        print(f"   [SENSE] Temp: {gpu['temp']}C | Power: {gpu['power']}W | Memory: {gpu['memory']}%")
        
        # 2. THINK
        cause, reason = think(gpu)
        print(f"   [THINK] Diagnosis: {cause}")
        print(f"   [THINK] Reason: {reason}")
        
        if cause == "HEALTHY":
            print(f"   [OK] GPU {gpu_id} is healthy. No action needed.")
            healthy += 1
            continue
        
        # 3. ACT
        fix = act(gpu, cause)
        
        # 4. VERIFY
        worked = verify(gpu_id, cause)
        
        # 5. LEARN
        learn(cause, fix, worked)
        
        if worked:
            fixed += 1
        else:
            failed += 1
            print(f"   [ESCALATE] Waking up senior engineer for GPU {gpu_id}!")
    
    # Final Report
    print("\n" + "=" * 60)
    print("SMART AGENT V3 REPORT")
    print("=" * 60)
    print(f"Total GPUs Checked: {num_gpus}")
    print(f"Healthy: {healthy}")
    print(f"Fixed by Agent: {fixed}")
    print(f"Need Human Help: {failed}")
    print(f"Memory Learned: {memory}")
    print("Agent finished. Training can continue!")
    print("=" * 60)

# Run the agent - Check 20 GPUs
# Change 20 to 1000 to check 1000 GPUs like OpenAI
if __name__ == "__main__":
    run_smart_agent(num_gpus=20)

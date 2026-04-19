import asyncio

# 1. Prompt Chaining — 3步串行
async def preprocess(user_input):
    print("\n[Step 1] Preprocessing message...")
    cleaned = user_input.strip().replace("  ", " ")
    return {"cleaned": cleaned}

async def classify(cleaned_data):
    print("[Step 2] Classifying support ticket...")
    text = cleaned_data["cleaned"].lower()
    if "refund" in text or "billing" in text:
        category = "Billing"
    elif "broken" in text or "error" in text:
        category = "Technical"
    elif "complaint" in text:
        category = "Complaint"
    else:
        category = "General"
    return {"category": category}

async def generate_draft(classified_data):
    print("[Step 3] Generating draft response...")
    cat = classified_data["category"]
    return f"Thank you for your message. This is a {cat.lower()} related request."

# 2. Routing 动态分支（4类）
async def route_response(category, draft):
    print(f"\n[Routing] Selected branch → {category}")
    if category == "Technical":
        return draft + " Please try restarting your device and checking connections."
    elif category == "Billing":
        return draft + " Our billing team will review refunds and charges within 24 hours."
    elif category == "Complaint":
        return draft + " We sincerely apologize and will escalate your issue to a supervisor."
    else:
        return draft + " We will reply to your general inquiry shortly."

# 3. Parallelization 并行任务
async def sentiment_analysis():
    await asyncio.sleep(0.2)
    return "Negative"

async def extract_entities():
    await asyncio.sleep(0.2)
    return {"product": "Electronics", "problem": "service issue"}

async def run_parallel():
    print("\n[Parallel] Running sentiment analysis + entity extraction concurrently...")
    sent, ent = await asyncio.gather(
        sentiment_analysis(),
        extract_entities()
    )
    return {"sentiment": sent, "entities": ent}

# 4. Reflection 反思优化2轮
async def reflection_loop(draft_response):
    print("\n[Reflection] Starting self-check & improvement")
    first_version = draft_response
    feedback = "Tone is too cold, needs more empathy and politeness."
    second_version = "We truly apologize for the inconvenience. " + first_version

    print(f"[Reflection] Before improvement:\n{first_version}")
    print(f"[Reflection] Feedback: {feedback}")
    print(f"[Reflection] After improvement:\n{second_version}")
    return second_version

# 主程序入口
async def main():
    user_msg = "My device is broken and I want a refund."

    # 1. Prompt Chaining 三步串联
    step1 = await preprocess(user_msg)
    step2 = await classify(step1)
    step3 = await generate_draft(step2)

    # 2. Routing 分支处理
    routed_text = await route_response(step2["category"], step3)

    # 3. 并行任务
    await run_parallel()

    # 4. 反思优化
    final_reply = await reflection_loop(routed_text)

    # 最终输出
    print("\n========================================")
    print("✅ Final Customer Support Response")
    print(final_reply)
    print("========================================")

if __name__ == "__main__":
    asyncio.run(main())
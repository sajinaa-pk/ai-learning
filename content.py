# # system = "You are a helpful assistant for a B2B ecommerce store. Only answer questions about products and orders. If asked anything else, politely refuse."


# # messages = [
# #     {"role": "user", "content": "What products do you have?"},
# #     {"role": "assistant", "content": "We have electronics, furniture and clothing."},
# #     {"role": "user", "content": "What is the capital of France?"}
# # ]

# # print("SYSTEM:", system)
# # print()
# # for msg in messages:
# #     print(f"{msg['role'].upper()}: {msg['content']}")

# # print()
# # print("Based on the system prompt, Claude would REFUSE the last question.")
# # print("Because it's outside the scope defined in the system prompt.")


# # text1 = "Hi"
# # text2 = "Say hello to Sajina who is learning AI development!"
# # text3 = "You are a helpful assistant for a B2B ecommerce store. Only answer questions about products and orders. If asked anything else, politely refuse."

# # def rough_token_count(text):
# #     return len(text) // 4

# # print("Understanding tokens:")
# # print()
# # print(f"'{text1}'")
# # print(f"  characters: {len(text1)}")
# # print(f"  rough tokens: {rough_token_count(text1)}")
# # print()
# # print(f"'{text2}'")
# # print(f"  characters: {len(text2)}")
# # print(f"  rough tokens: {rough_token_count(text2)}")
# # print()
# # print(f"System prompt:")
# # print(f"  characters: {len(text3)}")
# # print(f"  rough tokens: {rough_token_count(text3)}")
# # print()
# # print("Rule of thumb: 1 token = ~4 characters = ~0.75 words")
# # print("Claude Sonnet: $3 per 1 million tokens")
# # print(f"Your $5 credit = roughly {int(5 / 3 * 1_000_000):,} tokens")
# # print(f"At 500 tokens per call = roughly {int(5 / 3 * 1_000_000 / 500):,} API calls")



# import random

# prompt = "Give me a product name for a blue running shoe"

# def simulate_temperature(temp):
#     if temp == 0:
#         return "BlueStride Pro"
#     else:
#         options = [
#             "AzureRun X1",
#             "SkyDash Ultra",
#             "CeruleanSprint",
#             "BlueBolt Runner",
#             "IndigoStride"
#         ]
#         return random.choice(options)

# print("TEMPERATURE explained:")
# print()
# print(f"Prompt: '{prompt}'")
# print()
# print("temperature=0 (no creativity, always same answer):")
# for i in range(3):
#     print(f"  Run {i+1}: {simulate_temperature(0)}")

# print()
# print("temperature=1 (creative, different each time):")
# for i in range(3):
#     print(f"  Run {i+1}: {simulate_temperature(1)}")

# print()
# print("For product search (Week 1 project) → use temperature=0")
# print("You want CONSISTENT JSON output, not creative answers.")

conversation = [
    {"role": "user",      "content": "My name is Sajina"},
    {"role": "assistant", "content": "Nice to meet you Sajina!"},
    {"role": "user",      "content": "I work at Kernel Technology"},
    {"role": "assistant", "content": "Great, what do you do there?"},
    {"role": "user",      "content": "I am a senior backend engineer"},
    {"role": "assistant", "content": "Impressive! 7 years of experience?"},
    {"role": "user",      "content": "What is my name and where do I work?"},
]

total_chars = sum(len(m["content"]) for m in conversation)
rough_tokens = total_chars // 4

print("CONTEXT WINDOW explained:")
print()
print(f"Messages in conversation: {len(conversation)}")
print(f"Total characters: {total_chars}")
print(f"Rough tokens used: {rough_tokens}")
print()
print("Claude Sonnet context window: 200,000 tokens")
print(f"You used: {rough_tokens} tokens")
print(f"Remaining: {200_000 - rough_tokens:,} tokens")
print()
print("Claude can answer 'What is my name?' correctly")
print("because the ENTIRE conversation is sent every time.")
print()
print("When conversation exceeds 200,000 tokens?")
print("Oldest messages get dropped — Claude forgets early context.")
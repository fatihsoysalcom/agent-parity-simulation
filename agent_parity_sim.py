import random
import time

class Agent:
    def __init__(self, name, capabilities, knowledge):
        self.name = name
        self.capabilities = set(capabilities)
        self.knowledge = set(knowledge)
        self.tasks_completed = 0

    def perform_task(self, task, required_capabilities, required_knowledge):
        # Check for agent parity: sufficient capabilities and knowledge
        has_capabilities = required_capabilities.issubset(self.capabilities)
        has_knowledge = required_knowledge.issubset(self.knowledge)

        if has_capabilities and has_knowledge:
            print(f"{self.name} can perform '{task}'.")
            # Simulate task execution
            time.sleep(random.uniform(0.1, 0.5))
            self.tasks_completed += 1
            return True
        else:
            print(f"{self.name} cannot perform '{task}'. Missing capabilities: {required_capabilities - self.capabilities}, Missing knowledge: {required_knowledge - self.knowledge}")
            return False

    def __str__(self):
        return f"Agent(name='{self.name}', capabilities={list(self.capabilities)}, knowledge={list(self.knowledge)}, tasks_completed={self.tasks_completed})"

# --- Simulation Setup ---

# Define a set of common capabilities and knowledge
CORE_CAPABILITIES = {"data_retrieval", "analysis", "communication"}
CORE_KNOWLEDGE = {"user_profiles", "product_catalog"}

# Create agents with varying levels of parity
agents = [
    Agent("RecommenderBot", CORE_CAPABILITIES | {"personalization"}, CORE_KNOWLEDGE | {"purchase_history"}),
    Agent("InventoryManager", CORE_CAPABILITIES | {"stock_tracking"}, CORE_KNOWLEDGE | {"product_catalog" | {"warehouse_locations"}}),
    Agent("CustomerSupport", CORE_CAPABILITIES | {"communication"}, CORE_KNOWLEDGE | {"faq", "user_profiles"})
]

# Define tasks that require specific capabilities and knowledge
tasks = [
    ("Suggest Product", {"personalization", "analysis"}, {"purchase_history", "product_catalog"}),
    ("Check Stock", {"stock_tracking", "data_retrieval"}, {"warehouse_locations", "product_catalog"}),
    ("Answer FAQ", {"communication"}, {"faq"})
]

print("--- Initial Agent States ---")
for agent in agents:
    print(agent)
print("\n--- Task Execution ---")

# Simulate agents attempting to perform tasks
for task_name, req_caps, req_know in tasks:
    print(f"\nAttempting task: '{task_name}' (Requires capabilities: {req_caps}, knowledge: {req_know})")
    for agent in agents:
        agent.perform_task(task_name, req_caps, req_know)

print("\n--- Final Agent States ---")
for agent in agents:
    print(agent)

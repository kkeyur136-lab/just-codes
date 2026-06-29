def solve_problem():
    problem = input("🔍 What's the problem you want to solve? \n> ")
    print("\nLet's break it down:")
    print(f"- What do you already know about '{problem}'?")
    print("- What do you need to learn or explore?")
    print("- Who faces this problem and how?")

def prompt_questions():
    topic = input("\n🧠 Enter the topic to ask creative questions about: \n> ")
    print(f"\nHere are 3 creative questions to explore '{topic}':")
    print(f"1. What if {topic} worked in zero gravity?")
    print(f"2. How can we make {topic} so fun that kids want to use it every day?")
    print(f"3. What would {topic} look like in 2050?")

def imagine_ideas():
    print("\n🎨 Let’s imagine 3 wild or futuristic ideas:")
    idea_base = input("Enter a base idea or topic: \n> ")
    print("\nHere are your creative ideas:")
    print(f"1. A smart {idea_base} that talks and gives real-time advice.")
    print(f"2. A VR simulation of {idea_base} to teach it interactively.")
    print(f"3. A biodegradable version of {idea_base} made from seaweed.")

def create_project():
    idea = input("\n🛠️ Which idea do you want to turn into a project? \n> ")
    print("\nHere’s your project plan:")
    print(f"📌 Project Name: {idea.title()} Explorer")
    print(f"💡 What it does: Brings '{idea}' to real life with tech/tools.")
    print(f"📋 Steps: \n - Research\n - Sketch design\n - Collect materials\n - Build & Test")
    print(f"🔧 Materials: Arduino/Python, sensors, basic parts")

def evolve_idea():
    upgrade = input("\n🔁 How would you like to improve or expand your idea/project? \n> ")
    print("\nHere’s how we can evolve it:")
    print(f"- Add AI or sensors to make it smarter.")
    print(f"- Make it cheaper by using recycled materials.")
    print(f"- Add features like voice control or app integration.")
    print(f"- Try to use it in schools, villages, or public spaces.")

def main():
    print("🌟 Welcome to the SPICE Student AI Assistant 🌟")
    while True:
        print("\nChoose a step:")
        print("1. Solve (Understand the problem)")
        print("2. Prompt (Ask creative questions)")
        print("3. Imagine (Wild & creative ideas)")
        print("4. Create (Turn into a project)")
        print("5. Evolve (Improve the idea)")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            solve_problem()
        elif choice == '2':
            prompt_questions()
        elif choice == '3':
            imagine_ideas()
        elif choice == '4':
            create_project()
        elif choice == '5':
            evolve_idea()
        elif choice == '6':
            print("👋 Goodbye! Keep creating!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

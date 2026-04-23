#!/usr/bin/env python3
"""
🌍 AI Travel Planner — Powered by CrewAI
==========================================
Multi-Agent System that creates beautiful
HTML travel itineraries automatically.
"""

import sys
import os
from pathlib import Path

# ─── Path Setup ───────────────────────────
sys.path.insert(0, str(Path(__file__).parent))
from crew import TravelPlannerCrew


def get_user_input():
    """Get travel details from user"""
    print("\n" + "="*50)
    print("🌍  AI TRAVEL PLANNER — Powered by CrewAI")
    print("="*50)
    print("\nHello! Let's plan your perfect trip!\n")

    destination = input("📍 Where do you want to go? : ").strip()
    if not destination:
        destination = "Paris, France"

    days = input("📅 How many days? (default: 5) : ").strip()
    if not days or not days.isdigit():
        days = "5"

    budget = input("💰 What is your budget? (e.g. budget/moderate/luxury) : ").strip()
    if not budget:
        budget = "moderate"

    return destination, days, budget


def run():
    """Main function to run the Travel Planner"""

    # ─── Get User Input ───────────────────
    destination, days, budget = get_user_input()

    print("\n" + "="*50)
    print(f"🚀 Starting AI Travel Planner...")
    print(f"📍 Destination : {destination}")
    print(f"📅 Days        : {days}")
    print(f"💰 Budget      : {budget}")
    print("="*50 + "\n")

    inputs = {
        "destination": destination,
        "days": days,
        "budget": budget,
    }

    # ─── Run Crew ─────────────────────────
    try:
        result = TravelPlannerCrew().crew().kickoff(inputs=inputs)

        print("\n" + "="*50)
        print("✅ Travel Plan Generated Successfully!")
        print("="*50)

        # ─── Save Output ──────────────────
        output_path = Path("output/travel_plan.html")
        if output_path.exists():
            print(f"\n📄 HTML file saved at:")
            print(f"   {output_path.absolute()}")
            print(f"\n🌐 Open it in your browser to see")
            print(f"   your beautiful travel plan!")
        else:
            print("\n📄 Result:")
            print(result)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        raise


if __name__ == "__main__":
    run()

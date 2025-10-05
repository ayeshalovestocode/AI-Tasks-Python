# task6_market_research.py
# Market Research Agent for Nexus Smartwatch Pro 2

import random

class MarketResearchAgent:
    def __init__(self, product_name):
        self.product_name = product_name

    def find_competitors(self):
        """Simulated search for top competitors"""
        competitors = [
            {"name": "Apple Watch Series 9", "price": random.randint(130000, 180000), "features": ["ECG", "Always-On Display", "Health Tracking"], "sentiment": "Highly positive reviews for design and ecosystem"},
            {"name": "Samsung Galaxy Watch 6", "price": random.randint(95000, 125000), "features": ["Long battery life", "Sleep tracking", "Fast charging"], "sentiment": "Users like performance, but some complain about limited apps"},
            {"name": "Huawei Watch GT 4", "price": random.randint(65000, 90000), "features": ["Affordable", "Strong battery", "Fitness tracking"], "sentiment": "Good value for money, but lacks advanced apps"}
        ]
        return competitors

    def generate_report(self):
        """Generate structured market analysis report"""
        competitors = self.find_competitors()

        report = f"\n📊 Market Research Report for {self.product_name}\n"
        report += "=" * 60 + "\n\n"

        for comp in competitors:
            report += f"🔹 Competitor: {comp['name']}\n"
            report += f"💰 Price (PKR): {comp['price']}\n"
            report += f"⚙️ Key Features: {', '.join(comp['features'])}\n"
            report += f"🗣 Customer Sentiment: {comp['sentiment']}\n"
            report += "-" * 60 + "\n"

        report += "\n✅ Conclusion: The smartwatch market in Pakistan is competitive, with Apple targeting premium buyers, Samsung offering balance, and Huawei focusing on affordability. The Nexus Smartwatch Pro 2 should emphasize unique features and competitive pricing.\n"
        return report


if __name__ == "__main__":
    agent = MarketResearchAgent("Nexus Smartwatch Pro 2")
    final_report = agent.generate_report()
    print(final_report)


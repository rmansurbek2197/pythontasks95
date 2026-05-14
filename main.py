class Profile:
    def __init__(self, name, age, interests):
        self.name = name
        self.age = age
        self.interests = interests

class ProfileRecommender:
    def __init__(self, profiles):
        self.profiles = profiles

    def recommend(self, profile):
        recommended_profiles = []
        for p in self.profiles:
            if p != profile:
                similarity = self.calculate_similarity(profile, p)
                recommended_profiles.append((p, similarity))
        recommended_profiles.sort(key=lambda x: x[1], reverse=True)
        return recommended_profiles

    def calculate_similarity(self, profile1, profile2):
        similarities = 0
        for interest in profile1.interests:
            if interest in profile2.interests:
                similarities += 1
        return similarities

class SocialNetwork:
    def __init__(self):
        self.profiles = []

    def add_profile(self, profile):
        self.profiles.append(profile)

    def get_recommended_profiles(self, profile):
        recommender = ProfileRecommender(self.profiles)
        return recommender.recommend(profile)

def main():
    network = SocialNetwork()
    network.add_profile(Profile("John", 25, ["reading", "swimming", "Coding"]))
    network.add_profile(Profile("Alice", 27, ["reading", "hiking", "Coding"]))
    network.add_profile(Profile("Bob", 29, ["swimming", "hiking", "Coding"]))
    network.add_profile(Profile("Eve", 23, ["reading", "swimming", "Drawing"]))

    profile = network.profiles[0]
    recommended_profiles = network.get_recommended_profiles(profile)
    for i, (p, similarity) in enumerate(recommended_profiles):
        print(f"Recommended profile {i+1}: {p.name} (Similarity: {similarity})")

if __name__ == "__main__":
    main()
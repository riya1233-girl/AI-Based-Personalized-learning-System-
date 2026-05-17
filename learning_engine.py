"""
Learning Engine - Rule-based recommendation system.
Recommends courses based on user profile, interests, skill level, and progress.
"""

import json


class LearningEngine:
    """Rule-based learning engine for personalized course recommendations."""

    # Difficulty progression map
    DIFFICULTY_ORDER = {"beginner": 1, "intermediate": 2, "advanced": 3}

    def get_recommendations(self, user, all_courses, user_progress):
        """
        Generate personalized course recommendations.

        Args:
            user: dict with user profile (interests, skill_level, etc.)
            all_courses: list of all available course dicts
            user_progress: list of user's progress records

        Returns:
            list of recommended course dicts, sorted by relevance score
        """
        # Parse user interests
        try:
            interests = json.loads(user.get("interests", "[]"))
        except (json.JSONDecodeError, TypeError):
            interests = []

        interests_lower = [i.lower() for i in interests]
        user_level = user.get("skill_level", "beginner")
        user_level_num = self.DIFFICULTY_ORDER.get(user_level, 1)

        # Get IDs of completed/in-progress courses
        completed_course_ids = set()
        in_progress_course_ids = set()
        completed_categories = set()

        for p in user_progress:
            cid = p["course_id"]
            if p.get("completed"):
                completed_course_ids.add(cid)
            else:
                in_progress_course_ids.add(cid)

        # Find categories of completed courses
        for course in all_courses:
            if course["id"] in completed_course_ids:
                completed_categories.add(course.get("category", "").lower())

        # Score each course
        scored_courses = []
        for course in all_courses:
            # Skip already completed courses
            if course["id"] in completed_course_ids:
                continue

            score = 0
            category = course.get("category", "").lower()
            difficulty = course.get("difficulty", "beginner")
            diff_num = self.DIFFICULTY_ORDER.get(difficulty, 1)

            # Interest match: +30 points
            if any(interest in category for interest in interests_lower):
                score += 30

            # Skill level match: +20 if same level, +10 if one level away
            level_diff = abs(diff_num - user_level_num)
            if level_diff == 0:
                score += 20
            elif level_diff == 1:
                score += 10

            # In-progress bonus: +15 (encourage finishing started courses)
            if course["id"] in in_progress_course_ids:
                score += 15

            # Related to completed: +10 (build on existing knowledge)
            if category in completed_categories:
                score += 10

            # Slight randomization for variety: +0-5
            import random
            score += random.randint(0, 5)

            scored_courses.append({"course": course, "score": score})

        # Sort by score descending
        scored_courses.sort(key=lambda x: x["score"], reverse=True)

        return [item["course"] for item in scored_courses]

    def get_adaptive_difficulty(self, quiz_scores):
        """
        Determine the appropriate difficulty level based on recent quiz scores.

        Args:
            quiz_scores: list of recent quiz score percentages (0-100)

        Returns:
            recommended difficulty string
        """
        if not quiz_scores:
            return "beginner"

        avg_score = sum(quiz_scores) / len(quiz_scores)

        if avg_score >= 85:
            return "advanced"
        elif avg_score >= 60:
            return "intermediate"
        else:
            return "beginner"

    def get_learning_insights(self, user_progress, quiz_data):
        """
        Generate learning insights based on user's progress data.

        Args:
            user_progress: list of progress records
            quiz_data: list of quiz results

        Returns:
            dict with strengths, weaknesses, and suggestions
        """
        if not user_progress:
            return {
                "strengths": [],
                "weaknesses": [],
                "suggestions": [
                    "Start your first course to get personalized insights!"
                ],
            }

        # Analyze completion rates by category
        total = len(user_progress)
        completed = sum(1 for p in user_progress if p.get("completed"))
        completion_rate = (completed / total * 100) if total > 0 else 0

        # Analyze quiz performance
        scores = [p.get("quiz_score", 0) for p in user_progress if p.get("quiz_score") is not None]
        avg_score = sum(scores) / len(scores) if scores else 0

        strengths = []
        weaknesses = []
        suggestions = []

        if completion_rate >= 80:
            strengths.append("Excellent course completion rate!")
        elif completion_rate < 50:
            weaknesses.append("Low course completion rate")
            suggestions.append("Try setting daily learning goals to stay consistent")

        if avg_score >= 80:
            strengths.append("Strong quiz performance")
        elif avg_score < 60:
            weaknesses.append("Quiz scores could improve")
            suggestions.append("Review module content before attempting quizzes")

        if not strengths:
            strengths.append("Great start on your learning journey!")
        if not suggestions:
            suggestions.append("Keep up the momentum and try a new course!")

        return {
            "strengths": strengths,
            "weaknesses": weaknesses,
            "suggestions": suggestions,
            "completion_rate": round(completion_rate, 1),
            "average_quiz_score": round(avg_score, 1),
        }

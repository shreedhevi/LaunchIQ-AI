
# PrepWise AI - Role-Based Skill Gap Analysis Engine

def analyze_skill_gaps(results, target_role):

    category_scores = results["category_scores"]
    topic_scores = results["topic_scores"]
    details = results["details"]

    strengths = []
    improvement_areas = []
    topic_gaps = []
    recommendations = []

    # Analyse every category included in the student's assessment
    for category, data in category_scores.items():

        if data["total"] == 0:
            continue

        actual_score = (
            data["correct"] / data["total"]
        ) * 100

        required_score = 70

        if actual_score >= required_score:

            strengths.append({
                "category": category,
                "score": round(actual_score, 1),
                "required": required_score
            })

        else:

            gap = required_score - actual_score

            improvement_areas.append({
                "category": category,
                "score": round(actual_score, 1),
                "required": required_score,
                "gap": round(gap, 1)
            })

    # Find topics where the student answered incorrectly
    for topic, data in topic_scores.items():

        if data["total"] == 0:
            continue

        topic_percentage = (
            data["correct"] / data["total"]
        ) * 100

        if topic_percentage < 100:

            topic_gaps.append({
                "topic": topic,
                "score": round(topic_percentage, 1),
                "questions": data["total"]
            })

    # Generate recommendations based on weak categories
    for area in sorted(
        improvement_areas,
        key=lambda item: item["gap"],
        reverse=True
    ):

        category = area["category"]

        weak_topics = []

        for detail in details:

            if (
                detail["category"] == category
                and not detail["is_correct"]
            ):
                if detail["topic"] not in weak_topics:
                    weak_topics.append(detail["topic"])

        recommendations.append({
            "category": category,
            "priority": (
                "High" if area["score"] < 40 else "Medium"
            ),
            "score": area["score"],
            "required": area["required"],
            "topics_to_improve": weak_topics
        })

    return {
        "target_role": target_role,
        "strengths": strengths,
        "improvement_areas": improvement_areas,
        "topic_gaps": topic_gaps,
        "recommendations": recommendations
    }

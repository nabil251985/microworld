import re
from collections import Counter

from sklearn.feature_extraction.text import (
    TfidfVectorizer,
    ENGLISH_STOP_WORDS
)

from sklearn.metrics.pairwise import cosine_similarity


CUSTOM_STOP_WORDS = {
    "job", "candidate", "company", "role",
    "position", "required", "preferred",
    "responsibilities", "requirements",
    "ability", "looking", "join", "team",
    "work", "working", "including",
    "strong", "excellent", "years", "year",
    "must", "will", "etc", "good",
    "skills", "experience", "knowledge",
    "relevant", "successful"
}

STOP_WORDS = set(ENGLISH_STOP_WORDS).union(
    CUSTOM_STOP_WORDS
)

ALIASES = {
    "business development manager": "business development",
    "project management professional": "pmp",
    "microsoft excel": "excel",
    "ms excel": "excel",
    "customer relationship management": "crm",
    "search engine optimization": "seo",
    "artificial intelligence": "ai",
    "machine learning": "ml",
    "computer aided design": "cad"
}


def normalize_text(text):
    text = text.lower()

    for original, replacement in ALIASES.items():
        text = re.sub(
            r"\b" + re.escape(original) + r"\b",
            replacement,
            text
        )

    return text


def tokenize(text):
    text = normalize_text(text)

    words = re.findall(
        r"[a-z][a-z0-9+#]*(?:[.-][a-z0-9+#]+)*",
        text
    )

    return [
        word for word in words
        if word not in STOP_WORDS
        and len(word) > 1
    ]


def extract_keywords(text, limit=50):
    words = tokenize(text)
    frequency = Counter(words)

    return [
        word for word, count
        in frequency.most_common(limit)
    ]


def calculate_similarity(resume, job_description):
    vectorizer = TfidfVectorizer(
        tokenizer=tokenize,
        token_pattern=None,
        lowercase=False,
        ngram_range=(1, 2)
    )

    try:
        vectors = vectorizer.fit_transform([
            resume,
            job_description
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        return float(similarity * 100)

    except ValueError:
        return 0.0


def generate_recommendations(
    score,
    missing,
    keyword_score
):
    recommendations = []

    if score >= 80:
        recommendations.append(
            "Your resume has strong textual alignment "
            "with this job description."
        )

    elif score >= 60:
        recommendations.append(
            "Your resume has good alignment. "
            "Consider tailoring it further to the role."
        )

    else:
        recommendations.append(
            "Review the job requirements and highlight "
            "your relevant professional experience."
        )

    if missing:
        recommendations.append(
            "Review these missing keywords: "
            + ", ".join(missing[:10])
            + ". Include them only if they accurately "
              "represent your experience."
        )

    if keyword_score < 70:
        recommendations.append(
            "Consider improving your professional summary "
            "and core competencies section."
        )

    recommendations.append(
        "Quantify your achievements using measurable "
        "results, revenue, project values or percentages."
    )

    recommendations.append(
        "Highlight relevant certifications, tools, "
        "technical expertise and industry experience."
    )

    recommendations.append(
        "Avoid keyword stuffing or adding qualifications "
        "that you do not possess."
    )

    return recommendations


def analyze_resume(resume, job_description):
    resume_keywords = set(tokenize(resume))
    job_keywords = extract_keywords(job_description)

    if not job_keywords:
        raise ValueError(
            "The job description does not contain "
            "enough analyzable keywords."
        )

    matched = sorted(
        set(job_keywords).intersection(resume_keywords)
    )

    missing = sorted(
        set(job_keywords).difference(resume_keywords)
    )

    keyword_score = (
        len(matched) / len(job_keywords)
    ) * 100

    similarity_score = calculate_similarity(
        resume,
        job_description
    )

    overall_score = (
        keyword_score * 0.60
        + similarity_score * 0.40
    )

    overall_score = min(
        100.0,
        max(0.0, overall_score)
    )

    return {
        "score": round(overall_score, 2),
        "keyword_score": round(keyword_score, 2),
        "similarity_score": round(similarity_score, 2),
        "matched": matched,
        "missing": missing,
        "recommendations": generate_recommendations(
            overall_score,
            missing,
            keyword_score
        )
    }

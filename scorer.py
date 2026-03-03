from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def rank_resumes(resume_texts, job_description):
    documents = resume_texts + [job_description]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    feature_names = vectorizer.get_feature_names_out()
    jd_vector = tfidf_matrix[-1].toarray()[0]

    # Top 10 JD keywords
    top_indices = jd_vector.argsort()[-10:]
    jd_keywords = [feature_names[i] for i in top_indices]

    results = []

    for i in range(len(resume_texts)):
        resume_vector = tfidf_matrix[i]
        similarity = cosine_similarity(resume_vector, tfidf_matrix[-1])
        score = round(float(similarity[0][0]) * 100, 2)

        resume_text_lower = resume_texts[i].lower()
        missing_skills = [word for word in jd_keywords if word not in resume_text_lower]

        results.append({
            "score": score,
            "missing_skills": missing_skills
        })

    return results, jd_keywords
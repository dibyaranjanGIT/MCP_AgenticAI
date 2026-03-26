from vector_store import search

def get_user_progress(user_id, course_id):
    return {
        "completed_pct": 40,
        "last_lecture": "Kafka Basics"
    }

def search_course_content(query):
    results = search(query)
    return {"results": results}
from googleapiclient.discovery import build
from config import API_KEY

youtube = build("youtube", "v3", developerKey=API_KEY)

def get_video_comments(video_id, max_results=100):

    comments = []

    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=max_results,
        textFormat="plainText"
    )

    response = request.execute()

    for item in response["items"]:
        comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
        comments.append(comment)

    return comments


def get_video_stats(video_id):

    request = youtube.videos().list(
        part="snippet,statistics",
        id=video_id
    )

    response = request.execute()
    data = response["items"][0]

    title = data["snippet"]["title"]
    stats = data["statistics"]

    return {
        "title": title,
        "views": stats.get("viewCount",0),
        "likes": stats.get("likeCount",0),
        "comments": stats.get("commentCount",0)
    }

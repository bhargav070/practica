from uuid import UUID



from fastapi import APIRouter, Depends, HTTPException, Query, status

from sqlalchemy.orm import Session



from app.core.database import get_db

from app.core.deps import get_current_user

from app.core.entitlements import require_exam_uuid_for_code

from app.modules.notes.schemas import SubjectNotesGroup, TopicNoteResponse, TopicNoteSummary

from app.modules.subjects.service import list_subjects

from app.modules.topics.service import list_topics_by_subject

from app.shared.models import Subject, Topic, TopicNote, User



router = APIRouter(tags=["notes"])





@router.get("/notes", response_model=list[SubjectNotesGroup])

def list_exam_notes(

    exam_code: str = Query(default="upsc"),

    db: Session = Depends(get_db),

    user: User = Depends(get_current_user),

):

    """Notes are available to every authenticated student (free, paid, premium)."""

    del user  # auth required; content not gated by plan

    try:

        require_exam_uuid_for_code(db, exam_code)

    except ValueError:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found")



    subjects = list_subjects(db, exam_code=exam_code)

    out: list[SubjectNotesGroup] = []



    for subject in subjects:

        topics = list_topics_by_subject(db, subject_id=str(subject.id))

        topic_ids = [t.id for t in topics]

        notes_by_topic = {

            n.topic_id: n

            for n in db.query(TopicNote).filter(TopicNote.topic_id.in_(topic_ids)).all()

        } if topic_ids else {}



        topic_summaries: list[TopicNoteSummary] = []

        for topic in topics:

            note = notes_by_topic.get(topic.id)

            if not note:

                continue

            topic_summaries.append(

                TopicNoteSummary(

                    topic_id=str(topic.id),

                    topic_name=topic.name,

                    title=note.title,

                    summary=note.summary,

                    reading_time_min=note.reading_time_min,

                    is_locked=False,

                    subject_id=str(subject.id),

                    subject_name=subject.name,

                )

            )



        if topic_summaries:

            out.append(

                SubjectNotesGroup(

                    subject_id=str(subject.id),

                    subject_name=subject.name,

                    is_locked=False,

                    topics=topic_summaries,

                )

            )

    return out





@router.get("/subjects/{subject_id}/notes", response_model=list[TopicNoteSummary])

def list_subject_notes(subject_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):

    del user

    try:

        subject_uuid = UUID(subject_id)

    except ValueError:

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid subject_id")



    subject = db.query(Subject).filter(Subject.id == subject_uuid).first()

    if not subject:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Subject not found")



    rows = (

        db.query(Topic, TopicNote)

        .join(TopicNote, TopicNote.topic_id == Topic.id)

        .filter(Topic.subject_id == subject_uuid)

        .order_by(Topic.order.asc(), Topic.name.asc())

        .all()

    )



    return [

        TopicNoteSummary(

            topic_id=str(topic.id),

            topic_name=topic.name,

            title=note.title,

            summary=note.summary,

            reading_time_min=note.reading_time_min,

            is_locked=False,

            subject_id=str(subject.id),

            subject_name=subject.name,

        )

        for topic, note in rows

    ]





@router.get("/topics/{topic_id}/notes", response_model=TopicNoteResponse)

def get_topic_notes(topic_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):

    del user

    try:

        topic_uuid = UUID(topic_id)

    except ValueError:

        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid topic_id")



    topic = db.query(Topic).filter(Topic.id == topic_uuid).first()

    if not topic:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")



    subject = db.query(Subject).filter(Subject.id == topic.subject_id).first()

    if not subject:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Subject not found")



    note = db.query(TopicNote).filter(TopicNote.topic_id == topic_uuid).first()

    if not note:

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notes not available for this topic yet.")



    return TopicNoteResponse(

        topic_id=str(topic.id),

        topic_name=topic.name,

        subject_id=str(subject.id),

        subject_name=subject.name,

        title=note.title,

        summary=note.summary,

        reading_time_min=note.reading_time_min,

        content_blocks=note.content_blocks,

    )



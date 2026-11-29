import datetime
import uuid

from typing import Any
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID, JSONB
from backend.app.db.base import Base

class MediaSource(Base):
    __tablename__ = "media_sources"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(String(255))
    media_type: Mapped[str] = mapped_column(String(32))
    source_path: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(32), default="pending")
    progress: Mapped[int] = mapped_column(Integer, default=0)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    segments: Mapped[list["Segment"]] = relationship(
        back_populates='media_sources',
        cascade='all, delete-orphan'
    )

class Segment(Base):
    __tablename__ = "segments"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    media_source_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('media_sources.id', ondelete='CASCADE'), index=True)
    seq_index: Mapped[int] = mapped_column(Integer)
    start_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    end_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    text_en: Mapped[str] = mapped_column(Text)
    text_ru: Mapped[str | None] = mapped_column(Text, nullable=True)
    word_timings: Mapped[list[dict[str, Any]] | None] = mapped_column(JSONB, nullable=True)

    media_sources: Mapped["MediaSource"] = relationship(back_populates='segments')

class AnalysisCache(Base):
    __tablename__ = "analysis_cache"

    context_hash: Mapped[str] = mapped_column(String(64), primary_key=True)
    target_text: Mapped[str] = mapped_column(Text)
    context_text: Mapped[str] = mapped_column(Text)
    response_json: Mapped[dict[str, Any]] = mapped_column(JSONB)
    model_name: Mapped[str] = mapped_column(String(128))
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Vocabulary(Base):
    __tablename__ = "vocabulary"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    lemma: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    translation: Mapped[str] = mapped_column(Text)
    pos: Mapped[str | None] = mapped_column(String(32), nullable=True)
    status: Mapped[str] = mapped_column(String(16), default="new")
    # Anki style
    repetitions: Mapped[int] = mapped_column(Integer, default=0)
    interval_days: Mapped[int] = mapped_column(Integer, default=0)
    ease_factor: Mapped[float] = mapped_column(Float, default=2.5)
    next_review_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    occurrences: Mapped[list["WordOccurrence"]] = relationship(
        back_populates="vocabulary",
        cascade="all, delete-orphan",
    )


class WordOccurrence(Base):
    __tablename__ = "word_occurrences"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    vocabulary_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("vocabulary.id", ondelete="CASCADE"), index=True)
    media_source_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("media_sources.id", ondelete="SET NULL"), nullable=True)
    segment_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("segments.id", ondelete="SET NULL"), nullable=True)
    source_title: Mapped[str | None] = mapped_column(String(255), nullable=True)
    sentence_text: Mapped[str] = mapped_column(Text)
    audio_clip_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    snapshot_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    analysis_snapshot: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    vocabulary: Mapped["Vocabulary"] = relationship(back_populates="occurrences")



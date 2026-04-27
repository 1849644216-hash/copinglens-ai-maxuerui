"""Psychology-informed taxonomies for CopingLens AI."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class LabelSpec:
    name: str
    display_name: str
    keywords: List[str]
    description: str


STRESSOR_SPECS: Dict[str, LabelSpec] = {
    "academics_work": LabelSpec(
        name="academics_work",
        display_name="Academic / Work Stress",
        keywords=[
            "deadline", "exam", "assignment", "paper", "project", "grade", "lab",
            "work", "meeting", "internship", "task", "productivity", "deliverable",
            "课程", "作业", "考试", "论文", "项目", "实习", "开会", "任务", "绩效",
        ],
        description="Pressure from school, work, productivity, or performance demands.",
    ),
    "relationships": LabelSpec(
        name="relationships",
        display_name="Relationships",
        keywords=[
            "friend", "partner", "boyfriend", "girlfriend", "classmate", "conflict",
            "misunderstood", "lonely", "ignored", "social", "relationship",
            "朋友", "同学", "对象", "关系", "冲突", "误会", "孤独", "社交", "被忽视",
        ],
        description="Interpersonal strain, loneliness, and social conflict.",
    ),
    "family": LabelSpec(
        name="family",
        display_name="Family",
        keywords=[
            "parent", "mother", "father", "home", "family", "caregiving",
            "家里", "父母", "妈妈", "爸爸", "家庭", "回家", "照顾",
        ],
        description="Family expectations, conflict, obligations, or support.",
    ),
    "health": LabelSpec(
        name="health",
        display_name="Health",
        keywords=[
            "sleep", "tired", "headache", "ill", "pain", "sick", "hospital",
            "睡眠", "累", "疲惫", "头疼", "生病", "疼", "医院", "身体",
        ],
        description="Physical or mental health strain and somatic burden.",
    ),
    "future_uncertainty": LabelSpec(
        name="future_uncertainty",
        display_name="Future Uncertainty",
        keywords=[
            "future", "uncertain", "worry", "career", "graduation", "application",
            "choice", "unknown", "risk", "plan", "anxious about", "next step",
            "未来", "不确定", "担心", "毕业", "申请", "选择", "风险", "规划",
        ],
        description="Anxiety related to uncertainty, future planning, or life transitions.",
    ),
    "self_evaluation": LabelSpec(
        name="self_evaluation",
        display_name="Self-Evaluation",
        keywords=[
            "not good enough", "failure", "guilt", "ashamed", "confidence", "self-doubt",
            "worthless", "compare", "behind", "imposter",
            "不够好", "失败", "自责", "羞愧", "没自信", "怀疑自己", "比较", "落后",
        ],
        description="Negative self-appraisal and evaluation-related distress.",
    ),
    "technology_overload": LabelSpec(
        name="technology_overload",
        display_name="Technology Overload",
        keywords=[
            "screen", "online", "notification", "app", "algorithm", "phone", "message fatigue",
            "刷手机", "消息", "通知", "平台", "算法", "线上", "信息过载", "数字疲劳",
        ],
        description="Stress caused by digital overload and mediated communication.",
    ),
}


COPING_SPECS: Dict[str, LabelSpec] = {
    "problem_focused": LabelSpec(
        name="problem_focused",
        display_name="Problem-Focused Coping",
        keywords=[
            "plan", "solve", "schedule", "organize", "finish", "prioritize", "action",
            "plan out", "work on", "revise", "fix",
            "计划", "解决", "安排", "整理", "完成", "优先", "改", "处理",
        ],
        description="Direct action, planning, organization, or problem solving.",
    ),
    "support_seeking": LabelSpec(
        name="support_seeking",
        display_name="Support-Seeking",
        keywords=[
            "talked to", "asked for help", "shared with", "support", "comfort", "advice",
            "mentor", "therapist", "friend helped", "reached out",
            "倾诉", "求助", "找人聊", "支持", "安慰", "建议", "请教", "联系别人",
        ],
        description="Seeking emotional, informational, or practical support.",
    ),
    "emotion_regulation": LabelSpec(
        name="emotion_regulation",
        display_name="Emotion Regulation",
        keywords=[
            "breathe", "rest", "meditate", "calm down", "journal", "walk", "exercise",
            "sleep early", "music", "break",
            "深呼吸", "休息", "冥想", "平静", "写日记", "散步", "运动", "听音乐",
        ],
        description="Managing feelings through regulation, rest, or soothing activities.",
    ),
    "meaning_focused": LabelSpec(
        name="meaning_focused",
        display_name="Meaning-Focused Coping",
        keywords=[
            "learn from", "growth", "meaning", "grateful", "perspective", "acceptance",
            "value", "purpose", "reframe",
            "成长", "意义", "感谢", "换个角度", "接受", "价值", "目标", "重新理解",
        ],
        description="Finding meaning, reappraisal, values, and growth-oriented interpretation.",
    ),
    "avoidance": LabelSpec(
        name="avoidance",
        display_name="Avoidance",
        keywords=[
            "avoid", "escape", "scroll", "ignore", "delay", "procrastinate", "numb",
            "sleep all day", "pretend", "put off",
            "逃避", "拖延", "不想管", "刷手机", "忽视", "假装没事", "拖着",
        ],
        description="Withdrawal, delay, distraction, or disengagement from stressors.",
    ),
}


EMOTION_SPECS: Dict[str, LabelSpec] = {
    "anxiety": LabelSpec(
        name="anxiety",
        display_name="Anxiety",
        keywords=[
            "anxious", "nervous", "panic", "afraid", "worried", "tense",
            "焦虑", "紧张", "害怕", "慌", "担心",
        ],
        description="Threat, worry, uncertainty, and tension.",
    ),
    "sadness": LabelSpec(
        name="sadness",
        display_name="Sadness",
        keywords=[
            "sad", "down", "empty", "cry", "hopeless", "blue",
            "难过", "低落", "空", "想哭", "绝望",
        ],
        description="Sadness, low mood, and hopelessness.",
    ),
    "anger": LabelSpec(
        name="anger",
        display_name="Anger",
        keywords=[
            "angry", "annoyed", "frustrated", "irritated", "mad",
            "生气", "烦", "恼火", "愤怒", "委屈",
        ],
        description="Anger, frustration, and irritation.",
    ),
    "exhaustion": LabelSpec(
        name="exhaustion",
        display_name="Exhaustion",
        keywords=[
            "exhausted", "drained", "burned out", "fatigued", "worn out",
            "筋疲力尽", "耗尽", "倦怠", "累垮", "疲惫",
        ],
        description="Exhaustion, depletion, and burnout-like signals.",
    ),
    "hope": LabelSpec(
        name="hope",
        display_name="Hope",
        keywords=[
            "hopeful", "better", "encouraged", "relieved", "optimistic",
            "有希望", "好一些", "被鼓励", "松了一口气", "乐观",
        ],
        description="Hope, relief, and forward-looking emotional recovery.",
    ),
}

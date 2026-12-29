import topicsJson from '../../content/topics.json';
import questionsJson from '../../content/questions.json';

export type QType = 'mcq' | 'multi' | 'tf' | 'fill' | 'match' | 'label' | 'draw' | 'short';
export interface Question {
  id: string; topic: number; topic_title?: string; type: QType; difficulty: number; q: string; options: string[];
  answer: string; why: string; trap: string; src: string; flags: string; conf: 'high' | 'medium' | 'low'; origin: 'source' | 'generated';
  pairs?: [string, string][]; diagram?: string; markers?: string[]; rubric?: string[];
  concept?: string; bloom?: string; family: string; review_status: 'ok' | 'needs_review'; review_note?: string;
}
export interface Topic { n: number; en: string; ar: string; sec: string; lab: string; status: 'slides' | 'lab' | 'reference'; slides: string | null; priority: number; lesson: string; }

export const topics = topicsJson as Topic[];
export const questions = questionsJson as unknown as Question[];
export const qById = new Map(questions.map(q => [q.id, q]));
export const topicByN = (n: number) => topics.find(t => t.n === n);
export const TYPE_LABEL: Record<QType, string> = {
  mcq: 'اختيار من متعدد', multi: 'اختيار متعدد الإجابات', tf: 'صح / خطأ', fill: 'إكمال فراغ',
  match: 'توصيل', label: 'تسمية على الرسم', draw: 'رسم', short: 'إجابة قصيرة',
};
export const STATUS_LABEL = {
  slides: { t: 'مبني على شرائح المقرر', c: 'ok' },
  lab: { t: 'مبني على لاب 10 وأسئلة التدريب', c: 'mid' },
  reference: { t: 'مرجع عام — بانتظار شرائح المقرر', c: 'warn' },
} as const;
export const ERRORS: Record<string, string> = {
  knowledge_gap: 'فجوة معرفية', misunderstanding: 'فهم خاطئ', concept_confusion: 'خلط بين مفهومين',
  misread_question: 'قراءة خاطئة للسؤال', careless: 'خطأ سهو', diagram_interpretation: 'تفسير الرسم',
  weak_memorization: 'حفظ ضعيف', uncertain: 'تخمين بثقة منخفضة', application_failure: 'فشل في التطبيق', hc_misconception: 'مفهوم خاطئ بثقة عالية', unclassified: 'غير مصنّف',
};

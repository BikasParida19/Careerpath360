import re

with open("frontend/src/store/coursesStore.ts", encoding="utf-8") as f:
    content = f.read()

lines = content.split("\n")
course_lines = []
for line in lines:
    s = line.strip()
    if s.startswith("{id:") and "slug:" in s and "rating:" in s:
        course_lines.append("  " + s)

courses_body = ",\n".join(course_lines)

header = """import { create } from 'zustand';
import { Course, Lesson, Certificate, LeaderboardEntry } from '../types/lms';
import { api } from '../lib/api';

const mk = (id: string, cId: string, ord: number, title: string, ls: any[]): any => ({id, courseId:cId, title, orderIndex:ord, lessons:ls});
const ls = (id: string, mId: string, ord: number, title: string, vid: string, dur: number, md: string, done = false): any => ({id, moduleId:mId, title, videoUrl:vid, durationSeconds:dur, orderIndex:ord, isCompleted:done, contentMarkdown:md});

const INITIAL_COURSES: Course[] = [
"""

footer = """
];

const INITIAL_LEADERBOARD: LeaderboardEntry[] = [
  {id:'u1',name:'Alex Kumar',avatarUrl:'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150',collegeName:'Apex Institute of Tech',streakCount:14,totalXp:1850,readinessScore:78.5,rank:1},
  {id:'u2',name:'Priya Sharma',avatarUrl:'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=150',collegeName:'National Tech Institute',streakCount:19,totalXp:1720,readinessScore:76.0,rank:2},
  {id:'u3',name:'Rohan Verma',avatarUrl:'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=150',collegeName:'Apex Institute of Tech',streakCount:11,totalXp:1540,readinessScore:72.0,rank:3},
  {id:'u4',name:'Sneha Patel',avatarUrl:'https://images.unsplash.com/photo-1517841905240-472988babdf9?w=150',collegeName:'Tech University Bangalore',streakCount:8,totalXp:1390,readinessScore:68.5,rank:4},
  {id:'u5',name:'David Lee',avatarUrl:'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=150',collegeName:'Apex Institute of Tech',streakCount:6,totalXp:1210,readinessScore:65.0,rank:5},
];

interface CoursesState {
  courses: Course[]; activeCourse: Course | null; activeLesson: Lesson | null;
  certificates: Certificate[]; leaderboard: LeaderboardEntry[];
  selectedCategory: string; searchQuery: string; selectedLevel: string;
  setSearchQuery: (q: string) => void; setSelectedCategory: (c: string) => void;
  setSelectedLevel: (l: string) => void; setActiveCourse: (c: Course | null) => void;
  setActiveLesson: (l: Lesson | null) => void;
  enrollInCourse: (id: string) => void;
  completeLesson: (cId: string, lId: string) => { isCourseCompleted: boolean; cert?: Certificate };
  submitQuiz: (lId: string, answers: { questionIndex: number; selectedOptionIndex: number }[]) => { score: number; isPassed: boolean; xp: number };
  loadCourses: () => Promise<void>;
}

export const useCoursesStore = create<CoursesState>((set, get) => ({
  courses: INITIAL_COURSES, activeCourse: INITIAL_COURSES[0],
  activeLesson: INITIAL_COURSES[0].modules?.[0]?.lessons?.[0] || null,
  certificates: [], leaderboard: INITIAL_LEADERBOARD,
  selectedCategory: 'All', searchQuery: '', selectedLevel: 'All',
  setSearchQuery: (searchQuery) => set({ searchQuery }),
  setSelectedCategory: (selectedCategory) => set({ selectedCategory }),
  setSelectedLevel: (selectedLevel) => set({ selectedLevel }),
  setActiveCourse: (activeCourse) => set({ activeCourse }),
  setActiveLesson: (activeLesson) => set({ activeLesson }),
  enrollInCourse: (courseId) => {
    set({ courses: get().courses.map(c => c.id === courseId ? { ...c, isEnrolled: true, progressPct: 0 } : c) });
    api.post('/courses/' + courseId + '/enroll').catch(() => {});
  },
  completeLesson: (courseId, lessonId) => {
    let isCourseCompleted = false; let cert: Certificate | undefined;
    const updatedCourses = get().courses.map(course => {
      if (course.id !== courseId) return course;
      let tot = 0, done = 0;
      const updMods = (course.modules || []).map(m => ({ ...m, lessons: m.lessons.map(l => { tot++; if (l.id === lessonId || l.isCompleted) { done++; return { ...l, isCompleted: true }; } return l; }) }));
      const pct = Math.round((done / Math.max(tot, 1)) * 100); isCourseCompleted = pct >= 100;
      if (isCourseCompleted) cert = { id: 'cert-' + Date.now(), certCode: 'CP360-' + course.id.substring(0, 4).toUpperCase() + '-' + Date.now().toString(36).toUpperCase(), issuedAt: new Date().toISOString(), course: { title: course.title, category: course.category, totalDurationMin: course.totalDurationMin } };
      return { ...course, modules: updMods, progressPct: pct, isCompleted: isCourseCompleted };
    });
    const ac = updatedCourses.find(c => c.id === courseId) || null;
    const al = ac?.modules?.flatMap(m => m.lessons).find(l => l.id === lessonId) || null;
    set(s => ({ courses: updatedCourses, activeCourse: ac, activeLesson: al, certificates: cert ? [cert, ...s.certificates] : s.certificates }));
    api.post('/courses/lessons/' + lessonId + '/progress').catch(() => {});
    return { isCourseCompleted, cert };
  },
  submitQuiz: (lessonId, answers) => {
    const al = get().activeLesson; if (!al?.quiz) return { score: 0, isPassed: false, xp: 0 };
    let correct = 0; answers.forEach(a => { if (al.quiz!.questions[a.questionIndex]?.answerIndex === a.selectedOptionIndex) correct++; });
    const score = Math.round((correct / Math.max(al.quiz.questions.length, 1)) * 100);
    const isPassed = score >= al.quiz.passingScore;
    api.post('/courses/lessons/' + lessonId + '/quiz/submit', { answers }).catch(() => {});
    return { score, isPassed, xp: isPassed ? 50 : 10 };
  },
  loadCourses: async () => {
    try { const d: any = await api.get('/courses'); if (Array.isArray(d) && d.length > 0) set({ courses: d }); } catch {}
  },
}));
"""

final = header + courses_body + footer
with open("frontend/src/store/coursesStore.ts", "w", encoding="utf-8") as f:
    f.write(final)

print("Done. Lines:", len(final.split("\n")), "Chars:", len(final))

// Boards, stages and subjects of Ooz IG. One question bank per stage and subject, shared by the boards that teach it.
const SUBJECTS = {
  maths:      { en: 'Mathematics',              ar: 'الرياضيات',              icon: 'maths' },
  english:    { en: 'English',                  ar: 'اللغة الإنجليزية',        icon: 'english' },
  esl:        { en: 'English as a Second Language', ar: 'الإنجليزية لغةً ثانية', icon: 'esl' },
  science:    { en: 'Science',                  ar: 'العلوم',                 icon: 'science' },
  computing:  { en: 'Computing (ICT)',          ar: 'الحوسبة (ICT)',              icon: 'computing' },
  digital:    { en: 'Digital Literacy',         ar: 'الثقافة الرقمية',         icon: 'digital' },
  global:     { en: 'Global Perspectives',      ar: 'وجهات نظر عالمية',        icon: 'global' },
  humanities: { en: 'Humanities (Social Studies)', ar: 'الإنسانيات (الدراسات الاجتماعية)',        icon: 'humanities' },
  art:        { en: 'Art & Design',             ar: 'الفن والتصميم',           icon: 'art' },
  music:      { en: 'Music',                    ar: 'الموسيقى',               icon: 'music' },
  pe:         { en: 'Physical Education',       ar: 'التربية البدنية',         icon: 'pe' },
  wellbeing:  { en: 'Wellbeing',                ar: 'الرفاهية والصحة النفسية',  icon: 'wellbeing' }
};
const BOARDS = {
  cam: { en: 'Cambridge International', ar: 'كامبريدج الدولية', short: 'Cambridge', stageWord: { en: 'Stage', ar: 'المرحلة' },
    phases: [{ id: 'primary', en: 'Primary', ar: 'الابتدائية', stages: [1, 2, 3, 4, 5, 6] }, { id: 'lower', en: 'Lower Secondary', ar: 'الإعدادية', stages: [7, 8, 9] }],
    subjects: ['maths', 'english', 'esl', 'science', 'computing', 'digital', 'global', 'humanities', 'art', 'music', 'pe', 'wellbeing'] },
  edx: { en: 'Pearson Edexcel', ar: 'بيرسون إدكسل', short: 'Edexcel', stageWord: { en: 'Year', ar: 'السنة' },
    phases: [{ id: 'primary', en: 'iPrimary', ar: 'iPrimary', stages: [1, 2, 3, 4, 5, 6] }, { id: 'lower', en: 'iLowerSecondary', ar: 'iLowerSecondary', stages: [7, 8, 9] }],
    subjects: ['maths', 'english', 'science', 'computing', 'global'],
    rename: { global: { en: 'Global Citizenship', ar: 'المواطنة العالمية' } } }
};
const SOON = [{ en: 'IGCSE / International GCSE', ar: 'IGCSE' }, { en: 'O Level', ar: 'O Level' }, { en: 'AS & A Level', ar: 'AS و A Level' }];
const STAGES = [1, 2, 3, 4, 5, 6, 7, 8, 9];
const okBoard = b => Object.prototype.hasOwnProperty.call(BOARDS, b);
const okStage = s => STAGES.includes(Number(s));
const okSubject = (b, s) => okBoard(b) && BOARDS[b].subjects.includes(s);
if (typeof module !== 'undefined') module.exports = { SUBJECTS, BOARDS, SOON, STAGES, okBoard, okStage, okSubject };
if (typeof window !== 'undefined') window.IG_CURRICULUM = { SUBJECTS, BOARDS, SOON, STAGES };

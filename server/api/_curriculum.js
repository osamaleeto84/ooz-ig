// Boards, stages and subjects of Ooz IG. Cambridge banks live in data/s{stage}; Pearson Edexcel banks (own units and papers) in data/edx/s{stage}.
const SUBJECTS = {
  maths:      { en: 'Mathematics',              ar: 'الرياضيات',              icon: 'maths' },
  english:    { en: 'English',                  ar: 'اللغة الإنجليزية',        icon: 'english' },
  esl:        { en: 'English as a Second Language', ar: 'الإنجليزية لغةً ثانية', icon: 'esl' },
  science:    { en: 'Science',                  ar: 'العلوم',                 icon: 'science' },
  computing:  { en: 'Computing (ICT)',          ar: 'الحوسبة (ICT)',              icon: 'computing' },
  digital:    { en: 'Digital Literacy',         ar: 'الثقافة الرقمية',         icon: 'digital' },
  global:     { en: 'Global Perspectives',      ar: 'وجهات نظر عالمية',        icon: 'global' },
  humanities: { en: 'Humanities (Social Studies)', ar: 'الإنسانيات (الدراسات الاجتماعية)',        icon: 'humanities' },
  clickstart: { en: 'Click Start',              ar: 'Click Start',              icon: 'computing' },
  art:        { en: 'Art & Design',             ar: 'الفن والتصميم',           icon: 'art' },
  music:      { en: 'Music',                    ar: 'الموسيقى',               icon: 'music' },
  pe:         { en: 'Physical Education',       ar: 'التربية البدنية',         icon: 'pe' },
  wellbeing:  { en: 'Wellbeing',                ar: 'الرفاهية والصحة النفسية',  icon: 'wellbeing' },
  addmaths:   { en: 'Additional Mathematics',   ar: 'الرياضيات الإضافية',      icon: 'addmaths' },
  physics:    { en: 'Physics',                  ar: 'الفيزياء',               icon: 'physics' },
  chemistry:  { en: 'Chemistry',                ar: 'الكيمياء',               icon: 'chemistry' },
  biology:    { en: 'Biology',                  ar: 'الأحياء',                icon: 'biology' },
  ict:        { en: 'ICT',                      ar: 'تقنية المعلومات (ICT)',   icon: 'computing' },
  cs:         { en: 'Computer Science',         ar: 'علوم الحاسوب',           icon: 'cs' },
  business:   { en: 'Business Studies',         ar: 'إدارة الأعمال',          icon: 'business' },
  economics:  { en: 'Economics',                ar: 'الاقتصاد',               icon: 'economics' },
  accounting: { en: 'Accounting',               ar: 'المحاسبة',               icon: 'accounting' },
  geography:  { en: 'Geography',                ar: 'الجغرافيا',              icon: 'global' },
  arabic:     { en: 'Arabic',                   ar: 'اللغة العربية',           icon: 'arabic' },
  french:     { en: 'French',                   ar: 'اللغة الفرنسية',          icon: 'french' },
  history:    { en: 'History',                  ar: 'التاريخ',                icon: 'history' },
  envman:     { en: 'Environmental Management', ar: 'الإدارة البيئية',         icon: 'envman' },
  combined:   { en: 'Combined Science',         ar: 'العلوم المدمجة',          icon: 'science' },
  islamic:    { en: 'Islamic Studies',          ar: 'الدراسات الإسلامية',      icon: 'islamic' },
  sociology:  { en: 'Sociology',                ar: 'علم الاجتماع',           icon: 'sociology' },
  furthermaths: { en: 'Further Mathematics',    ar: 'الرياضيات المتقدمة',      icon: 'addmaths' }
};
const IGCSE_SUBJECTS = ['maths', 'addmaths', 'physics', 'chemistry', 'biology', 'combined', 'english', 'esl', 'arabic', 'french', 'ict', 'cs', 'business', 'economics', 'accounting', 'geography', 'history', 'global', 'envman', 'islamic', 'sociology'];
const OL_SUBJECTS = ['maths', 'addmaths', 'physics', 'chemistry', 'biology', 'combined', 'english', 'arabic', 'french', 'cs', 'business', 'economics', 'accounting', 'geography', 'history', 'global', 'envman', 'islamic', 'sociology'];
// Pearson Edexcel International GCSE: no Environmental Management or Sociology; Global Citizenship (4GL1) instead of Global Perspectives
const EDX_IGCSE_SUBJECTS = ['maths', 'addmaths', 'physics', 'chemistry', 'biology', 'combined', 'english', 'esl', 'arabic', 'french', 'ict', 'cs', 'business', 'economics', 'accounting', 'geography', 'history', 'islamic', 'global'];
const AL_SUBJECTS = ['maths', 'furthermaths', 'physics', 'chemistry', 'biology', 'cs', 'ict', 'business', 'economics', 'accounting'];
const BOARDS = {
  cam: { en: 'Cambridge International', ar: 'كامبريدج الدولية', short: 'Cambridge', stageWord: { en: 'Stage', ar: 'المرحلة' },
    phases: [{ id: 'primary', en: 'Primary', ar: 'الابتدائية', stages: [1, 2, 3, 4, 5, 6] }, { id: 'lower', en: 'Lower Secondary', ar: 'الإعدادية', stages: [7, 8, 9] },
      { id: 'igcse', en: 'IGCSE', ar: 'IGCSE', stages: [10], label: { en: 'IGCSE', ar: 'IGCSE' }, subjects: IGCSE_SUBJECTS, tiers: true },
      { id: 'olevel', en: 'O Level', ar: 'O Level', stages: [13], label: { en: 'O Level', ar: 'O Level' }, subjects: OL_SUBJECTS },
      { id: 'alevel', en: 'AS & A Level', ar: 'AS و A Level', stages: [11, 12], labels: { 11: { en: 'AS Level', ar: 'AS Level' }, 12: { en: 'A Level (A2)', ar: 'A Level (A2)' } }, subjects: AL_SUBJECTS }],
    subjects: ['maths', 'english', 'esl', 'science', 'computing', 'digital', 'global', 'humanities', 'art', 'music', 'pe', 'wellbeing'] },
  edx: { en: 'Pearson Edexcel', ar: 'بيرسون إدكسل', short: 'Edexcel', stageWord: { en: 'Year', ar: 'السنة' },
    phases: [{ id: 'primary', en: 'iPrimary', ar: 'iPrimary', stages: [1, 2, 3, 4, 5, 6] }, { id: 'lower', en: 'iLowerSecondary', ar: 'iLowerSecondary', stages: [7, 8, 9] },
      { id: 'igcse', en: 'International GCSE', ar: 'International GCSE', stages: [10], label: { en: 'International GCSE', ar: 'International GCSE' }, subjects: EDX_IGCSE_SUBJECTS, tiers: true },
      { id: 'alevel', en: 'International AS & A Level', ar: 'International AS و A Level', stages: [11, 12], labels: { 11: { en: 'International AS', ar: 'International AS' }, 12: { en: 'International A Level (A2)', ar: 'International A Level (A2)' } }, subjects: AL_SUBJECTS }],
    subjects: ['maths', 'english', 'science', 'computing', 'global'],
    rename: { global: { en: 'Global Citizenship', ar: 'المواطنة العالمية' }, addmaths: { en: 'Further Pure Mathematics', ar: 'الرياضيات البحتة الإضافية' }, combined: { en: 'Science (Double Award)', ar: 'العلوم (مزدوجة)' }, ict: { en: 'Information Technology', ar: 'تقنية المعلومات' }, english: { en: 'English Language A', ar: 'اللغة الإنجليزية (A)' } } }
};
const SOON = [];
const STAGES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 11, 12];
const phaseOf = (b, st) => (BOARDS[b] || BOARDS.cam).phases.find(p => p.stages.includes(Number(st))) || null;
const subjectsFor = (b, st) => { const p = phaseOf(b, st); return (p && p.subjects) || (BOARDS[b] || BOARDS.cam).subjects; };
const hasTiers = (b, st) => { const p = phaseOf(b, st); return !!(p && p.tiers); };
const stageName = (b, st, lang) => { const B = BOARDS[b] || BOARDS.cam, p = phaseOf(b, st); const L = p && (p.labels ? p.labels[Number(st)] : p.label); return L ? L[lang] || L.en : B.stageWord[lang] + ' ' + st; };
const okBoard = b => Object.prototype.hasOwnProperty.call(BOARDS, b);
const okStage = s => STAGES.includes(Number(s));
// Click Start (Cambridge University Press, levels 1-8) is a tab inside Computing
const okSubject = (b, s, st) => s === 'clickstart' ? okSubject(b, 'computing', st) && (st == null || (Number(st) >= 1 && Number(st) <= 8)) : okBoard(b) && (st == null ? BOARDS[b].subjects.concat(b === 'edx' ? EDX_IGCSE_SUBJECTS : IGCSE_SUBJECTS.concat(OL_SUBJECTS), AL_SUBJECTS).includes(s) : subjectsFor(b, st).includes(s));
if (typeof module !== 'undefined') module.exports = { SUBJECTS, BOARDS, SOON, STAGES, okBoard, okStage, okSubject, subjectsFor, hasTiers, stageName };
if (typeof window !== 'undefined') window.IG_CURRICULUM = { SUBJECTS, BOARDS, SOON, STAGES, subjectsFor, hasTiers, stageName };

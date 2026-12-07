import { useState, type SVGProps } from "react";

type IconProps = SVGProps<SVGSVGElement>;

function Icon({ children, ...props }: IconProps) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      {...props}
    >
      {children}
    </svg>
  );
}

const Sparkles = (props: IconProps) => (
  <Icon {...props}>
    <path d="m12 3-1.05 3.04a5 5 0 0 1-3.01 3.01L5 10l2.94.95a5 5 0 0 1 3.01 3.01L12 17l1.05-3.04a5 5 0 0 1 3.01-3.01L19 10l-2.94-.95a5 5 0 0 1-3.01-3.01L15 3" />
    <path d="m5 16-.45 1.3A2.8 2.8 0 0 1 3 19l1.55.7A2.8 2.8 0 0 1 6 21l.45-1.3A2.8 2.8 0 0 1 8 18l-1.55-.7A2.8 2.8 0 0 1 5 16Z" />
  </Icon>
);

const Mail = (props: IconProps) => (
  <Icon {...props}>
    <rect x="3" y="5" width="18" height="14" rx="3" />
    <path d="m4 7 8 6 8-6" />
  </Icon>
);

const Question = (props: IconProps) => (
  <Icon {...props}>
    <circle cx="12" cy="12" r="9" />
    <path d="M9.8 9a2.3 2.3 0 1 1 3.5 2c-.8.5-1.3 1-1.3 2M12 17h.01" />
  </Icon>
);

const FileText = (props: IconProps) => (
  <Icon {...props}>
    <path d="M6 3h8l4 4v14H6Z" />
    <path d="M14 3v5h5M9 13h6M9 17h5" />
  </Icon>
);

const Scan = (props: IconProps) => (
  <Icon {...props}>
    <path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M8 12h8M9 9h6M9 15h6" />
  </Icon>
);

const Chart = (props: IconProps) => (
  <Icon {...props}>
    <path d="M5 20V10M12 20V4M19 20v-7" />
  </Icon>
);

const Book = (props: IconProps) => (
  <Icon {...props}>
    <path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H11v16H6.5A2.5 2.5 0 0 0 4 21.5Z" />
    <path d="M20 5.5A2.5 2.5 0 0 0 17.5 3H13v16h4.5a2.5 2.5 0 0 1 2.5 2.5Z" />
  </Icon>
);

const Settings = (props: IconProps) => (
  <Icon {...props}>
    <circle cx="12" cy="12" r="3" />
    <path d="M19.4 15a1.7 1.7 0 0 0 .34 1.88l.06.06-2.83 2.83-.06-.06a1.7 1.7 0 0 0-1.88-.34 1.7 1.7 0 0 0-1.03 1.56V21h-4v-.09A1.7 1.7 0 0 0 9 19.36a1.7 1.7 0 0 0-1.88.34l-.06.06-2.83-2.83.06-.06A1.7 1.7 0 0 0 4.63 15 1.7 1.7 0 0 0 3.07 14H3v-4h.09A1.7 1.7 0 0 0 4.64 9a1.7 1.7 0 0 0-.34-1.88l-.06-.06 2.83-2.83.06.06A1.7 1.7 0 0 0 9 4.63a1.7 1.7 0 0 0 1-1.56V3h4v.09A1.7 1.7 0 0 0 15 4.64a1.7 1.7 0 0 0 1.88-.34l.06-.06 2.83 2.83-.06.06A1.7 1.7 0 0 0 19.37 9c.23.62.82 1 1.48 1H21v4h-.09A1.7 1.7 0 0 0 19.4 15Z" />
  </Icon>
);

const History = (props: IconProps) => (
  <Icon {...props}>
    <path d="M3 12a9 9 0 1 0 3-6.7L3 8" />
    <path d="M3 3v5h5M12 7v5l3 2" />
  </Icon>
);

const Upload = (props: IconProps) => (
  <Icon {...props}>
    <path d="M12 16V4m0 0L7.5 8.5M12 4l4.5 4.5" />
    <path d="M5 14v4a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-4" />
  </Icon>
);

const Shield = (props: IconProps) => (
  <Icon {...props}>
    <path d="M12 3 5 6v5c0 4.6 2.8 8.2 7 10 4.2-1.8 7-5.4 7-10V6l-7-3Z" />
    <path d="m9 12 2 2 4-4" />
  </Icon>
);

const Arrow = (props: IconProps) => (
  <Icon {...props}>
    <path d="M5 12h14m-5-5 5 5-5 5" />
  </Icon>
);

const Search = (props: IconProps) => (
  <Icon {...props}>
    <circle cx="11" cy="11" r="7" />
    <path d="m20 20-4-4" />
  </Icon>
);

const sampleEmail =
  "Сайн байна уу,\n\nТаны бүртгэлтэй холбоотой яаралтай мэдээлэл байна. Доорх холбоосоор орж нууц үгээ баталгаажуулна уу. Хэрэв 24 цагийн дотор баталгаажуулахгүй бол таны бүртгэл хаагдах болно.\n\nХүндэтгэсэн,\nДэмжлэгийн баг";

const services = [
  {
    id: "email",
    label: "Имэйл шинжилгээ",
    shortLabel: "Имэйл",
    description: "Спам, залилан илрүүлэх",
    icon: Mail,
    inputTitle: "Имэйлийн агуулга",
    inputHelp: "Шинжлэх текстээ доорх талбарт оруулна уу",
    placeholder:
      "Имэйлийн агуулгыг энд бичих эсвэл хуулж оруулна уу...\n\nЖишээ нь: Сайн байна уу, таны бүртгэлийг баталгаажуулах шаардлагатай байна...",
    action: "Шинжилгээ эхлүүлэх",
    sample: sampleEmail,
    accept: ".txt,.md,.pdf,.docx,image/*",
  },
  {
    id: "qa",
    label: "QA туслах",
    shortLabel: "QA",
    description: "Асуултад ухаалгаар хариулах",
    icon: Question,
    inputTitle: "Контекст мэдээлэл",
    inputHelp: "Асуулт болон холбогдох мэдээллээ оруулна уу",
    placeholder:
      "Хариулт гаргах мэдээллийн текстээ энд оруулна уу...\n\nЖишээ нь: Ажилтан жил бүр ажлын 15 өдрийн үндсэн амралт эдэлнэ.",
    action: "Хариулт авах",
    sample:
      "Ажилтан жил бүр ажлын 15 өдрийн үндсэн амралт эдэлнэ. Амралтын хугацааг захирал батлана.",
    accept: ".txt,.md,.pdf,.docx,image/*",
  },
  {
    id: "document",
    label: "Баримт унших",
    shortLabel: "Баримт",
    description: "Агуулга нэгтгэж, задлан шинжлэх",
    icon: FileText,
    inputTitle: "Баримтын агуулга",
    inputHelp: "Баримт оруулах эсвэл текстийг нь хуулна уу",
    placeholder:
      "Баримтын текстийг энд хуулж оруулах эсвэл PDF, TXT файл сонгоно уу...\n\nAI нь гол санаа, түлхүүр мэдээллийг автоматаар нэгтгэнэ.",
    action: "Баримт унших",
    sample:
      "Төслийн тайлан\n\n2025 оны эхний улиралд хэрэглэгчийн тоо 24 хувиар өсөж, нийт 12,450-д хүрсэн. Дараагийн улиралд гар утасны апп хөгжүүлж эхлэхээр төлөвлөсөн.",
    accept: ".txt,.md,.pdf,.docx",
  },
  {
    id: "ocr",
    label: "OCR уншигч",
    shortLabel: "OCR",
    description: "Зурагнаас текст таних",
    icon: Scan,
    inputTitle: "Зураг эсвэл скан",
    inputHelp: "Текст таних зураг, PDF баримтаа оруулна уу",
    placeholder:
      "Зураг эсвэл PDF файлаа доорх «Файл оруулах» товчоор сонгоно уу...\n\nТанигдсан текст энэ талбарт харагдана.",
    action: "Текст таних",
    sample:
      "Танигдсан текстийн жишээ\n\nНэхэмжлэх №2025-104\nОгноо: 2025.05.12\nНийт дүн: 248,000₮",
    accept: "image/*,.pdf",
  },
] as const;

type ServiceId = (typeof services)[number]["id"];

const navItems = [
  { label: "Шинжилгээ", icon: Sparkles },
  { label: "Түүх", icon: History },
  { label: "Статистик", icon: Chart },
  { label: "Гарын авлага", icon: Book },
];

type AnalysisResult = {
  title: string;
  badge: string;
  description: string;
  danger: boolean;
  tags: string[];
  confidence?: number;
  output?: string;
};

type HistoryItem = {
  id: number;
  serviceLabel: string;
  preview: string;
  badge: string;
  time: string;
};

type PredictResponse = {
  label: string;
  is_spam: boolean;
  real_prob: number;
  spam_prob: number;
  confidence: number;
};

type QaResponse = { answer: string | null; confidence: number };
type DocumentResponse = { text: string };
type OcrResponse = { text: string; ocr_available: boolean };

async function request<T>(url: string, init: RequestInit): Promise<T> {
  const response = await fetch(url, init);
  const data = (await response.json().catch(() => ({}))) as T & { error?: string };
  if (!response.ok || data.error) {
    throw new Error(data.error ?? "Серверийн алдаа гарлаа.");
  }
  return data;
}

function postJson<T>(url: string, body: unknown): Promise<T> {
  return request<T>(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

function postFile<T>(url: string, file: File): Promise<T> {
  const body = new FormData();
  body.append("file", file);
  return request<T>(url, { method: "POST", body });
}

function fileToDataUrl(file: File): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result as string);
    reader.onerror = () => reject(new Error("Файлыг уншиж чадсангүй."));
    reader.readAsDataURL(file);
  });
}

export default function App() {
  const [email, setEmail] = useState("");
  const [question, setQuestion] = useState("");
  const [pendingFile, setPendingFile] = useState<File | null>(null);
  const [activeService, setActiveService] = useState<ServiceId>("email");
  const [activeNav, setActiveNav] = useState("Шинжилгээ");
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [history, setHistory] = useState<HistoryItem[]>([]);

  const characterCount = email.length;
  const service = services.find((item) => item.id === activeService) ?? services[0];
  const ServiceIcon = service.icon;
  const usesFile = activeService === "document" || activeService === "ocr";

  const canAnalyze =
    (Boolean(pendingFile) || Boolean(email.trim())) &&
    (activeService !== "qa" || Boolean(question.trim()));

  const resetWork = () => {
    setResult(null);
    setError(null);
  };

  const changeService = (id: ServiceId) => {
    setActiveService(id);
    setEmail("");
    setQuestion("");
    setPendingFile(null);
    resetWork();
  };

  const handleFile = async (file: File) => {
    resetWork();
    if (!usesFile && /\.(txt|md)$/i.test(file.name)) {
      setPendingFile(null);
      setEmail((await file.text()).slice(0, 5000));
      return;
    }
    setEmail("");
    setPendingFile(file);
  };

  const extractFile = async (file: File): Promise<string> => {
    if (file.type.startsWith("image/")) {
      const data = await postJson<OcrResponse>("/ocr", { image: await fileToDataUrl(file) });
      if (!data.ocr_available) throw new Error("OCR серверт идэвхгүй байна.");
      if (!data.text) throw new Error("Зурагнаас текст танигдсангүй.");
      return data.text;
    }
    return (await postFile<DocumentResponse>("/qa/document", file)).text;
  };

  const runService = async (): Promise<AnalysisResult> => {
    let text = email.trim();
    if (pendingFile) {
      text = (await extractFile(pendingFile)).trim();
      setEmail(text);
      setPendingFile(null);
    }

    if (activeService === "email") {
      const data = await postJson<PredictResponse>("/predict", { text });
      return {
        title: data.is_spam ? "Сэжигтэй имэйл" : "Найдвартай имэйл",
        badge: data.label,
        description: data.is_spam
          ? "Яаралтай үйлдэл шаардаж, хувийн мэдээлэл авахыг оролдсон шинж илэрлээ."
          : "Спам эсвэл залилангийн шинж илрээгүй.",
        danger: data.is_spam,
        confidence: data.confidence,
        tags: [`Спам ${data.spam_prob}%`, `Жинхэнэ ${data.real_prob}%`],
      };
    }

    if (activeService === "qa") {
      const data = await postJson<QaResponse>("/qa", {
        context: text,
        question: question.trim(),
      });
      return {
        title: "AI хариулт бэлэн",
        badge: "ХАРИУЛТ",
        description:
          "Оруулсан мэдээлэлд үндэслэн хамгийн тохирох хариултыг боловсрууллаа. Эх сурвалжтай тулган шалгахыг зөвлөж байна.",
        danger: false,
        confidence: Number((data.confidence * 100).toFixed(1)),
        tags: ["Монгол хэл", "Контекст ашигласан"],
        output: data.answer || "Өгсөн контекстоос хариулт олдсонгүй.",
      };
    }

    const isOcr = activeService === "ocr";
    return {
      title: isOcr ? "Текст амжилттай танилаа" : "Баримтын текст бэлэн",
      badge: isOcr ? "OCR БЭЛЭН" : "ТЕКСТ",
      description: isOcr
        ? "Баримтын текстийг таньж, засварлахад бэлэн болголоо."
        : "Баримтын текстийг задлан гаргалаа.",
      danger: false,
      tags: [`${text.length.toLocaleString()} тэмдэгт`],
      output: text,
    };
  };


  const analyze = async () => {
    if (!canAnalyze || isAnalyzing) return;
    setIsAnalyzing(true);
    resetWork();
    const preview = (pendingFile?.name ?? email).replace(/\s+/g, " ").trim().slice(0, 60);
    try {
      const next = await runService();
      setResult(next);
      setHistory((prev) => [
        {
          id: Date.now(),
          serviceLabel: service.label,
          preview: preview || next.title,
          badge: next.badge,
          time: new Date().toLocaleTimeString("mn-MN", { hour: "2-digit", minute: "2-digit" }),
        },
        ...prev,
      ]);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Алдаа гарлаа. Дахин оролдоно уу.");
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#f7f8fa] text-[#15161a]">
      <div className="app-shell">
        <aside className="sidebar">
          <div className="brand">
            <div className="brand-mark">
              <Sparkles className="h-5 w-5" />
            </div>
            <span>MailMind</span>
          </div>

          <nav className="nav-list" aria-label="Үндсэн цэс">
            <p className="nav-label">ҮНДСЭН ЦЭС</p>
            {navItems.map(({ label, icon: NavIcon }) => (
              <button
                key={label}
                className={`nav-item ${activeNav === label ? "nav-item-active" : ""}`}
                onClick={() => setActiveNav(label)}
              >
                <NavIcon className="h-[19px] w-[19px]" />
                <span>{label}</span>
              </button>
            ))}
          </nav>

          <div className="sidebar-bottom">
            <div className="model-card">
              <div className="mb-3 flex items-center justify-between">
                <span className="model-label">AI ЗАГВАР</span>
                <span className="status-dot" />
              </div>
              <div className="text-sm font-semibold text-[#25262b]">MongolBERT v2.1</div>
              <div className="mt-1 text-xs text-[#7a7d86]">Нарийвчлал 97.4%</div>
            </div>
            <button className="profile-button">
              <span className="avatar">Б</span>
              <span className="min-w-0 flex-1 text-left">
                <span className="block truncate text-sm font-semibold">Бат-Эрдэнэ</span>
                <span className="block text-xs text-[#8b8e97]">Администратор</span>
              </span>
              <Settings className="h-[18px] w-[18px] text-[#878a93]" />
            </button>
          </div>
        </aside>

        <main className="main-content">
          <header className="topbar">
            <div className="mobile-brand">
              <div className="brand-mark">
                <Sparkles className="h-4 w-4" />
              </div>
              <span>MailMind</span>
            </div>
            <div className="search-box">
              <Search className="h-4 w-4" />
              <input aria-label="Хайх" placeholder="Хайх..." />
              <kbd>⌘ K</kbd>
            </div>
            <div className="top-actions">
              <span className="secure-label">
                <Shield className="h-4 w-4" />
                Өгөгдөл хамгаалагдсан
              </span>
              <button className="help-button">?</button>
            </div>
          </header>

          <div className="page-wrap">
            <section className="hero-copy">
              <div className="eyebrow">
                <span className="eyebrow-icon">
                  <Sparkles className="h-3.5 w-3.5" />
                </span>
                Хиймэл оюунт имэйл шинжээч
              </div>
              <h1>
                Имэйлээ ухаалгаар
                <br />
                шинжлүүлээрэй.
              </h1>
              <p>
                Имэйлийн агуулгыг секундын дотор шинжилж, спам болон залилангийн эрсдэлийг Монгол
                хэл дээр илрүүлнэ.
              </p>
            </section>

            <section className="service-switcher" aria-label="AI үйлчилгээ сонгох">
              {services.map(({ id, label, shortLabel, description, icon: ServiceOptionIcon }) => (
                <button
                  key={id}
                  className={`service-option ${activeService === id ? "service-option-active" : ""}`}
                  onClick={() => changeService(id)}
                >
                  <span className="service-icon">
                    <ServiceOptionIcon className="h-5 w-5" />
                  </span>
                  <span className="service-copy">
                    <strong className="service-label">
                      <span className="service-full-label">{label}</span>
                      <span className="service-short-label">{shortLabel}</span>
                    </strong>
                    <small>{description}</small>
                  </span>
                  {activeService === id && <span className="service-check">✓</span>}
                </button>
              ))}
            </section>

            {activeNav === "Түүх" && (
              <section className="history-panel" aria-label="Шинжилгээний түүх">
                <h2>Шинжилгээний түүх</h2>
                {history.length === 0 ? (
                  <p>Одоогоор шинжилгээ хийгдээгүй байна.</p>
                ) : (
                  <ul>
                    {history.map((item) => (
                      <li key={item.id}>
                        <strong>{item.serviceLabel}</strong>
                        <span className="history-preview">{item.preview}</span>
                        <span className="history-badge">{item.badge}</span>
                        <time>{item.time}</time>
                      </li>
                    ))}
                  </ul>
                )}
              </section>
            )}

            {activeNav !== "Түүх" && (
            <section className="workspace-grid">
              <div className="compose-card">
                <div className="card-heading">
                  <div>
                    <div className="heading-icon">
                      <ServiceIcon className="h-5 w-5" />
                    </div>
                    <div>
                      <h2>{service.inputTitle}</h2>
                      <p>{service.inputHelp}</p>
                    </div>
                  </div>
                  <button
                    className="sample-button"
                    onClick={() => {
                      setEmail(service.sample);
                      setPendingFile(null);
                      resetWork();
                    }}
                  >
                    Жишээ текст
                  </button>
                </div>

                {activeService === "qa" && (
                  <input
                    className="question-input"
                    aria-label="Асуулт"
                    placeholder="Асуултаа энд бичнэ үү... Жишээ нь: Жилийн үндсэн амралт хэдэн хоног вэ?"
                    value={question}
                    maxLength={500}
                    onChange={(event) => {
                      setQuestion(event.target.value);
                      resetWork();
                    }}
                  />
                )}

                <div className="editor-wrap">
                  <textarea
                    value={email}
                    onChange={(event) => {
                      setEmail(event.target.value);
                      setPendingFile(null);
                      resetWork();
                    }}
                    placeholder={service.placeholder}
                    maxLength={5000}
                  />
                  <div className="editor-footer">
                    <label className="upload-button">
                      <Upload className="h-4 w-4" />
                      Файл оруулах
                      <input
                        type="file"
                        accept={service.accept}
                        className="sr-only"
                        onChange={(event) => {
                          const file = event.target.files?.[0];
                          event.target.value = "";
                          if (file) void handleFile(file);
                        }}
                      />
                    </label>
                    {pendingFile && <span className="file-name">{pendingFile.name}</span>}
                    <span>{characterCount.toLocaleString()} / 5,000</span>
                  </div>
                </div>

                {error && (
                  <p className="form-error" role="alert">
                    {error}
                  </p>
                )}

                <div className="compose-actions">
                  <button
                    className="clear-button"
                    onClick={() => {
                      setEmail("");
                      setQuestion("");
                      setPendingFile(null);
                      resetWork();
                    }}
                    disabled={!email && !question && !pendingFile}
                  >
                    Цэвэрлэх
                  </button>
                  <button className="analyze-button" onClick={analyze} disabled={!canAnalyze || isAnalyzing}>
                    {isAnalyzing ? (
                      <>
                        <span className="loader" />
                        Шинжилж байна...
                      </>
                    ) : (
                      <>
                        {service.action}
                        <Arrow className="h-[18px] w-[18px]" />
                      </>
                    )}
                  </button>
                </div>
              </div>

              <aside className={`result-card ${result ? "result-card-ready" : ""}`}>
                {result ? (
                  <div className="result-content">
                    <div className="result-top">
                      <span className="danger-icon">
                        <Shield className="h-6 w-6" />
                      </span>
                      <span className="danger-badge">{result.badge}</span>
                    </div>
                    <p className="result-kicker">ШИНЖИЛГЭЭНИЙ ҮР ДҮН</p>
                    <h3>{result.title}</h3>
                    <p className="result-description">{result.description}</p>
                    {result.confidence !== undefined && (
                      <div className="confidence-block">
                        <div className="confidence-row">
                          <span>Итгэлцлийн түвшин</span>
                          <strong>{result.confidence}%</strong>
                        </div>
                        <div className="meter">
                          <span style={{ width: `${result.confidence}%` }} />
                        </div>
                      </div>
                    )}
                    {result.output && <pre className="result-output">{result.output}</pre>}
                    <div className="signals">
                      <p>
                        {activeService === "email" ? "Илэрсэн шинжүүд" : "Боловсруулсан мэдээлэл"}
                      </p>
                      {result.tags.map((tag) => (
                        <span key={tag}>{tag}</span>
                      ))}
                    </div>
                  </div>
                ) : (
                  <div className="empty-result">
                    <div className="result-orbit">
                      <div className="result-orbit-inner">
                        <Sparkles className="h-7 w-7" />
                      </div>
                    </div>
                    <p className="result-kicker">ШИНЖИЛГЭЭНИЙ ҮР ДҮН</p>
                    <h3>Үр дүн энд харагдана</h3>
                    <p>Үйлчилгээнд шаардлагатай мэдээллээ оруулаад эхлүүлэх товчийг дарна уу.</p>
                    <div className="result-placeholder">
                      <span />
                      <span />
                      <span />
                    </div>
                  </div>
                )}
              </aside>
            </section>
            )}

            <section className="stats-row">
              <div>
                <strong>1,248</strong>
                <span>Өнөөдөр шинжилсэн</span>
              </div>
              <div>
                <strong>97.4%</strong>
                <span>Загварын нарийвчлал</span>
              </div>
              <div>
                <strong>&lt; 0.8 сек</strong>
                <span>Дундаж хугацаа</span>
              </div>
              <div className="privacy-note">
                <Shield className="h-5 w-5" />
                <span>
                  <strong>Нууцлал хамгаалагдсан</strong>
                  Таны имэйлийг бид хадгалахгүй
                </span>
              </div>
            </section>
          </div>
        </main>
      </div>
    </div>
  );
}

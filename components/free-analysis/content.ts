import type { LandingFaq } from "@/lib/data/landings";
import type { FreeAnalysisLocale } from "./FreeAnalysisForm";

/**
 * Copy for `/free-analysis/`. The conditions are the offer's own terms: when
 * they change, bump `TERMS_VERSION` in `lib/analysisRequest.ts` and `updated`.
 */
export interface FreeAnalysisContent {
  seoTitle: string;
  seoDescription: string;
  breadcrumb: string;
  eyebrow: string;
  title: string;
  titleAccent: string;
  intro: string;
  cta: string;
  stepsTitle: string;
  steps: { title: string; text: string }[];
  includedTitle: string;
  included: string[];
  excludedTitle: string;
  excluded: string[];
  termsTitle: string;
  termsIntro: string;
  terms: string[];
  /** Shown under the conditions; the full terms and privacy pages still apply. */
  termsFooter: [string, string, string, string, string];
  updated: string;
  faqTitle: string;
  /** Questions people search for (Search Console), answered on the page and in FAQPage. */
  faq: LandingFaq[];
  /** Link to the Excel dashboard guide, for people who want to build one themselves. */
  guide: [string, string, string];
}

export const freeAnalysisContent: Record<FreeAnalysisLocale, FreeAnalysisContent> = {
  es: {
    seoTitle: "Análisis de datos gratis con tu Excel — ShineTechData",
    seoDescription:
      "Sube tu Excel, Google Sheets o export de QuickBooks y recibe gratis un análisis de tus ventas o clientes. Sin equipo de datos ni tarjeta, en 3 días.",
    breadcrumb: "Análisis gratis",
    eyebrow: "Gratis · Sin compromiso",
    title: "Tu análisis gratis, ",
    titleAccent: "hecho con tus datos",
    intro:
      "¿Tu negocio vive en hojas de Excel? Sube el archivo (o un export de Google Sheets, QuickBooks o tu punto de venta) y te enviamos un análisis descriptivo: qué pasó en tu negocio, explicado con gráficos claros. Sin equipo de datos, sin tarjeta y sin letra pequeña.",
    cta: "Subir mis datos",
    stepsTitle: "Cómo funciona",
    steps: [
      { title: "Sube tu archivo", text: "Un Excel o CSV de hasta 4 MB con tus ventas, clientes o inventario. Sirve un export de Google Sheets, QuickBooks o tu punto de venta." },
      { title: "Lo revisamos", text: "Si una columna no está clara te escribimos antes de empezar." },
      { title: "Recibe tu análisis", text: "En un plazo de 3 días hábiles te llega a tu correo." },
    ],
    includedTitle: "Qué incluye",
    included: [
      "Un análisis descriptivo: totales, promedios y conteos de tus datos.",
      "Tendencias en el tiempo (por día, semana, mes o año) si tus datos tienen fechas.",
      "Rankings: productos, clientes, categorías o sucursales que más pesan.",
      "Comparaciones entre periodos y la distribución de tus valores.",
      "Una ronda de preguntas por correo si algo no está claro.",
    ],
    excludedTitle: "Qué no incluye",
    excluded: [
      "Predicciones, pronósticos ni modelos de machine learning.",
      "Recomendaciones de negocio ni asesoría financiera, legal o fiscal.",
      "Limpieza profunda de datos ni unir varios archivos o fuentes.",
      "Conexión a tus sistemas (ERP, base de datos, punto de venta) ni actualización automática.",
      "Cambios ilimitados ni seguimiento del análisis después de entregarlo.",
    ],
    termsTitle: "Condiciones del análisis gratis",
    termsIntro: "Son pocas y sencillas. Al enviar tus datos aceptas lo siguiente:",
    terms: [
      "Es gratis y sin compromiso. No pedimos tarjeta ni pago. Un análisis gratis por empresa.",
      "El análisis es solo informativo y descriptivo: muestra lo que hay en tus datos. No es asesoría ni una recomendación de qué hacer.",
      "Su exactitud depende de tus datos. Si el archivo tiene errores o le faltan datos, el análisis los reflejará.",
      "Confirmas que tienes derecho a compartir el archivo y que no incluye datos sensibles (cédulas, tarjetas, datos de salud o contraseñas).",
      "Usamos tu archivo solo para preparar tu análisis. No lo vendemos ni lo compartimos con nadie, y lo borramos dentro de los 30 días siguientes a la entrega.",
      "Puedes pedir que borremos tu archivo en cualquier momento escribiendo a contact@shinetechdata.com.",
      "Podemos rechazar una solicitud si los datos no alcanzan para un análisis o están fuera de este alcance. Si pasa, te avisamos.",
      "Podemos escribirte para ofrecerte un servicio relacionado. Decir que no es suficiente: no insistimos.",
    ],
    termsFooter: [
      "También aplican nuestros ",
      "términos de servicio",
      " y nuestra ",
      "política de privacidad",
      ".",
    ],
    updated: "Última actualización: 1 de diciembre de 2026",
    faqTitle: "Preguntas frecuentes",
    faq: [
      {
        question: "¿Para qué le sirve un análisis de datos a mi pequeña empresa?",
        answer:
          "Si revisas tus ventas, gastos o clientes en varias hojas de Excel cada semana, un análisis junta esos números y te muestra qué está pasando: qué vende más, qué meses suben o bajan y quién compra. La forma más rápida de verlo es con tus propios datos, y para eso es este análisis gratis.",
      },
      {
        question: "¿Necesito saber programar o tener un equipo de datos?",
        answer: "No. Solo necesitas exportar tus datos a Excel o CSV. Nosotros hacemos el análisis; tú solo lo lees.",
      },
      {
        question: "¿Funciona con Google Sheets, QuickBooks o mi punto de venta?",
        answer:
          "Sí, siempre que puedas exportar los datos. En Google Sheets usa Archivo > Descargar > Microsoft Excel o CSV; en QuickBooks y la mayoría de puntos de venta, exporta el reporte de ventas a Excel.",
      },
      {
        question: "¿El análisis se actualiza automáticamente?",
        answer:
          "No. El análisis gratis muestra los datos del archivo que nos enviaste. Un reporte que se actualiza solo, conectado a Excel, Power BI o tus sistemas, es un servicio aparte que podemos cotizarte si lo necesitas.",
      },
      {
        question: "¿Qué pasa con mi archivo después?",
        answer:
          "Lo usamos solo para tu análisis, no lo compartimos y lo borramos dentro de los 30 días siguientes a la entrega. Si quieres que lo borremos antes, escríbenos a contact@shinetechdata.com.",
      },
    ],
    guide: [
      "¿Prefieres hacerlo tú? Lee cómo ",
      "hacer un dashboard en Excel que se actualice solo",
      ".",
    ],
  },
  en: {
    seoTitle: "Free Data Analysis From Your Excel File — ShineTechData",
    seoDescription:
      "Upload your Excel, Google Sheets or QuickBooks export and get a free analysis of your sales or customers. No data team, no card, in 3 business days.",
    breadcrumb: "Free analysis",
    eyebrow: "Free · No commitment",
    title: "Your free analysis, ",
    titleAccent: "built from your data",
    intro:
      "Does your business run on spreadsheets? Upload the file (or an export from Google Sheets, QuickBooks or your point of sale) and we'll send you a descriptive analysis: what happened in your business, explained with clear charts. No data team, no card and no fine print.",
    cta: "Upload my data",
    stepsTitle: "How it works",
    steps: [
      { title: "Upload your file", text: "An Excel or CSV file up to 4 MB with your sales, customers or inventory. An export from Google Sheets, QuickBooks or your point of sale works." },
      { title: "We review it", text: "If a column is unclear, we email you before we start." },
      { title: "Get your analysis", text: "Within 3 business days it reaches your inbox." },
    ],
    includedTitle: "What's included",
    included: [
      "A descriptive analysis: totals, averages and counts from your data.",
      "Trends over time (by day, week, month or year) if your data has dates.",
      "Rankings: the products, customers, categories or branches that weigh the most.",
      "Period-over-period comparisons and how your values are distributed.",
      "One round of questions by email if anything is unclear.",
    ],
    excludedTitle: "What's not included",
    excluded: [
      "Predictions, forecasts or machine learning models.",
      "Business recommendations or financial, legal or tax advice.",
      "Deep data cleaning or merging several files or sources.",
      "Connecting to your systems (ERP, database, point of sale) or automatic refreshes.",
      "Unlimited changes or follow-up work on the analysis after delivery.",
    ],
    termsTitle: "Free analysis conditions",
    termsIntro: "They're few and simple. By sending your data you accept the following:",
    terms: [
      "It's free with no commitment. We don't ask for a card or payment. One free analysis per company.",
      "The analysis is informational and descriptive only: it shows what's in your data. It isn't advice or a recommendation of what to do.",
      "Its accuracy depends on your data. If the file has errors or gaps, the analysis will reflect them.",
      "You confirm you have the right to share the file and that it contains no sensitive data (ID numbers, cards, health data or passwords).",
      "We use your file only to prepare your analysis. We don't sell it or share it with anyone, and we delete it within 30 days after delivery.",
      "You can ask us to delete your file at any time by writing to contact@shinetechdata.com.",
      "We may decline a request if the data isn't enough for an analysis or falls outside this scope. If that happens, we'll let you know.",
      "We may write to offer you a related service. Saying no is enough: we won't insist.",
    ],
    termsFooter: ["Our ", "terms of service", " and ", "privacy policy", " also apply."],
    updated: "Last updated: December 1, 2026",
    faqTitle: "Frequently asked questions",
    faq: [
      {
        question: "What does a data analysis do for a small business?",
        answer:
          "If you check sales, expenses or customers across several spreadsheets every week, an analysis brings those numbers together and shows what's happening: what sells most, which months go up or down and who buys. The quickest way to see it is with your own data, which is what this free analysis is for.",
      },
      {
        question: "Do I need to code or have a data team?",
        answer: "No. You only need to export your data to Excel or CSV. We do the analysis; you just read it.",
      },
      {
        question: "Does it work with Google Sheets, QuickBooks or my point of sale?",
        answer:
          "Yes, as long as you can export the data. In Google Sheets use File > Download > Microsoft Excel or CSV; in QuickBooks and most point-of-sale systems, export the sales report to Excel.",
      },
      {
        question: "Does the analysis update automatically?",
        answer:
          "No. The free analysis shows the data in the file you sent. A report that updates on its own, connected to Excel, Power BI or your systems, is a separate service we can quote if you need it.",
      },
      {
        question: "What happens to my file afterwards?",
        answer:
          "We use it only for your analysis, don't share it, and delete it within 30 days after delivery. If you want it deleted sooner, email contact@shinetechdata.com.",
      },
    ],
    guide: [
      "Rather build a dashboard yourself? Read how to ",
      "build an Excel dashboard that updates automatically",
      ".",
    ],
  },
};

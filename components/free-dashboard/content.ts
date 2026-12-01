import type { LandingFaq } from "@/lib/data/landings";
import type { FreeDashboardLocale } from "./FreeDashboardForm";

/**
 * Copy for `/free-dashboard/`. The conditions are the offer's own terms: when
 * they change, bump `TERMS_VERSION` in `lib/analysisRequest.ts` and `updated`.
 */
export interface FreeDashboardContent {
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
  /** Link to the Excel dashboard guide, for people who want to build it themselves. */
  guide: [string, string, string];
}

export const freeDashboardContent: Record<FreeDashboardLocale, FreeDashboardContent> = {
  es: {
    seoTitle: "Dashboard gratis con tus datos de Excel — ShineTechData",
    seoDescription:
      "Sube tu Excel, Google Sheets o export de QuickBooks y recibe gratis un dashboard de tus ventas o clientes. Sin equipo de datos ni tarjeta, en 3 días.",
    breadcrumb: "Dashboard gratis",
    eyebrow: "Gratis · Sin compromiso",
    title: "Tu dashboard gratis, ",
    titleAccent: "hecho con tus datos",
    intro:
      "¿Tu negocio vive en hojas de Excel? Sube el archivo (o un export de Google Sheets, QuickBooks o tu punto de venta) y te enviamos un dashboard descriptivo: qué pasó en tu negocio, en gráficos claros. Sin equipo de datos, sin tarjeta y sin letra pequeña.",
    cta: "Subir mis datos",
    stepsTitle: "Cómo funciona",
    steps: [
      { title: "Sube tu archivo", text: "Un Excel o CSV de hasta 4 MB con tus ventas, clientes o inventario. Sirve un export de Google Sheets, QuickBooks o tu punto de venta." },
      { title: "Lo revisamos", text: "Si una columna no está clara te escribimos antes de empezar." },
      { title: "Recibe tu dashboard", text: "En un plazo de 3 días hábiles te llega a tu correo, listo para ver." },
    ],
    includedTitle: "Qué incluye",
    included: [
      "Un dashboard descriptivo: totales, promedios y conteos de tus datos.",
      "Tendencias en el tiempo (por día, semana, mes o año) si tus datos tienen fechas.",
      "Rankings: productos, clientes, categorías o sucursales que más pesan.",
      "Comparaciones entre periodos y la distribución de tus valores.",
      "Entrega en el formato y diseño que prefieras (Power BI, Excel, Looker Studio o PDF, con los colores de tu marca si quieres), o lo decidimos nosotros.",
      "Una ronda de preguntas por correo si algo no está claro.",
    ],
    excludedTitle: "Qué no incluye",
    excluded: [
      "Predicciones, pronósticos ni modelos de machine learning.",
      "Recomendaciones de negocio ni asesoría financiera, legal o fiscal.",
      "Limpieza profunda de datos ni unir varios archivos o fuentes.",
      "Conexión a tus sistemas (ERP, base de datos, punto de venta) ni actualización automática.",
      "Cambios ilimitados ni mantenimiento del dashboard después de entregarlo.",
    ],
    termsTitle: "Condiciones del dashboard gratis",
    termsIntro: "Son pocas y sencillas. Al enviar tus datos aceptas lo siguiente:",
    terms: [
      "Es gratis y sin compromiso. No pedimos tarjeta ni pago. Un dashboard gratis por empresa.",
      "El dashboard es solo informativo y descriptivo: muestra lo que hay en tus datos. No es asesoría ni una recomendación de qué hacer.",
      "Su exactitud depende de tus datos. Si el archivo tiene errores o le faltan datos, el dashboard los reflejará.",
      "Confirmas que tienes derecho a compartir el archivo y que no incluye datos sensibles (cédulas, tarjetas, datos de salud o contraseñas).",
      "Usamos tu archivo solo para preparar tu dashboard. No lo vendemos ni lo compartimos con nadie, y lo borramos dentro de los 30 días siguientes a la entrega.",
      "Puedes pedir que borremos tu archivo en cualquier momento escribiendo a contact@shinetechdata.com.",
      "Podemos rechazar una solicitud si los datos no alcanzan para un dashboard o están fuera de este alcance. Si pasa, te avisamos.",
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
        question: "¿Mi pequeña empresa necesita un dashboard?",
        answer:
          "Si revisas tus ventas, gastos o clientes en varias hojas de Excel cada semana, sí: un dashboard junta esos números en una sola vista. La forma más rápida de saberlo es ver el tuyo con tus propios datos, y para eso es este dashboard gratis.",
      },
      {
        question: "¿Necesito saber programar o tener un equipo de datos?",
        answer:
          "No. Solo necesitas exportar tus datos a Excel o CSV. Nosotros armamos el dashboard; tú solo lo miras.",
      },
      {
        question: "¿Funciona con Google Sheets, QuickBooks o mi punto de venta?",
        answer:
          "Sí, siempre que puedas exportar los datos. En Google Sheets usa Archivo > Descargar > Microsoft Excel o CSV; en QuickBooks y la mayoría de puntos de venta, exporta el reporte de ventas a Excel.",
      },
      {
        question: "¿El dashboard gratis se actualiza automáticamente?",
        answer:
          "No. El dashboard gratis muestra los datos del archivo que nos enviaste. Un dashboard que se actualiza solo, conectado a Excel, Power BI o tus sistemas, es un servicio aparte que podemos cotizarte si lo necesitas.",
      },
      {
        question: "¿En qué herramienta y diseño me lo entregan?",
        answer:
          "Tú eliges: Power BI, Excel, Looker Studio o PDF, y si quieres con los colores de tu marca o un estilo que te guste. Si te da igual, lo decidimos nosotros según lo que mejor muestre tus datos. No tienes que pagar licencias para verlo.",
      },
      {
        question: "¿Qué pasa con mi archivo después?",
        answer:
          "Lo usamos solo para tu dashboard, no lo compartimos y lo borramos dentro de los 30 días siguientes a la entrega. Si quieres que lo borremos antes, escríbenos a contact@shinetechdata.com.",
      },
    ],
    guide: [
      "¿Prefieres hacerlo tú? Lee cómo ",
      "hacer un dashboard en Excel que se actualice solo",
      ".",
    ],
  },
  en: {
    seoTitle: "Free Dashboard From Your Excel Data — ShineTechData",
    seoDescription:
      "Upload your Excel, Google Sheets or QuickBooks export and get a free dashboard of your sales or customers. No data team, no card, in 3 business days.",
    breadcrumb: "Free dashboard",
    eyebrow: "Free · No commitment",
    title: "Your free dashboard, ",
    titleAccent: "built from your data",
    intro:
      "Does your business run on spreadsheets? Upload the file (or an export from Google Sheets, QuickBooks or your point of sale) and we'll send you a descriptive dashboard: what happened in your business, in clear charts. No data team, no card and no fine print.",
    cta: "Upload my data",
    stepsTitle: "How it works",
    steps: [
      { title: "Upload your file", text: "An Excel or CSV file up to 4 MB with your sales, customers or inventory. An export from Google Sheets, QuickBooks or your point of sale works." },
      { title: "We review it", text: "If a column is unclear, we email you before we start." },
      { title: "Get your dashboard", text: "Within 3 business days it reaches your inbox, ready to view." },
    ],
    includedTitle: "What's included",
    included: [
      "A descriptive dashboard: totals, averages and counts from your data.",
      "Trends over time (by day, week, month or year) if your data has dates.",
      "Rankings: the products, customers, categories or branches that weigh the most.",
      "Period-over-period comparisons and how your values are distributed.",
      "Delivery in the format and design you prefer (Power BI, Excel, Looker Studio or PDF, in your brand colors if you like), or we decide for you.",
      "One round of questions by email if anything is unclear.",
    ],
    excludedTitle: "What's not included",
    excluded: [
      "Predictions, forecasts or machine learning models.",
      "Business recommendations or financial, legal or tax advice.",
      "Deep data cleaning or merging several files or sources.",
      "Connecting to your systems (ERP, database, point of sale) or automatic refreshes.",
      "Unlimited changes or maintaining the dashboard after delivery.",
    ],
    termsTitle: "Free dashboard conditions",
    termsIntro: "They're few and simple. By sending your data you accept the following:",
    terms: [
      "It's free with no commitment. We don't ask for a card or payment. One free dashboard per company.",
      "The dashboard is informational and descriptive only: it shows what's in your data. It isn't advice or a recommendation of what to do.",
      "Its accuracy depends on your data. If the file has errors or gaps, the dashboard will reflect them.",
      "You confirm you have the right to share the file and that it contains no sensitive data (ID numbers, cards, health data or passwords).",
      "We use your file only to prepare your dashboard. We don't sell it or share it with anyone, and we delete it within 30 days after delivery.",
      "You can ask us to delete your file at any time by writing to contact@shinetechdata.com.",
      "We may decline a request if the data isn't enough for a dashboard or falls outside this scope. If that happens, we'll let you know.",
      "We may write to offer you a related service. Saying no is enough: we won't insist.",
    ],
    termsFooter: ["Our ", "terms of service", " and ", "privacy policy", " also apply."],
    updated: "Last updated: December 1, 2026",
    faqTitle: "Frequently asked questions",
    faq: [
      {
        question: "Does a small business need a dashboard?",
        answer:
          "If you check sales, expenses or customers across several spreadsheets every week, yes: a dashboard puts those numbers in one view. The quickest way to know is to see yours with your own data, which is what this free dashboard is for.",
      },
      {
        question: "Do I need to code or have a data team?",
        answer: "No. You only need to export your data to Excel or CSV. We build the dashboard; you just look at it.",
      },
      {
        question: "Does it work with Google Sheets, QuickBooks or my point of sale?",
        answer:
          "Yes, as long as you can export the data. In Google Sheets use File > Download > Microsoft Excel or CSV; in QuickBooks and most point-of-sale systems, export the sales report to Excel.",
      },
      {
        question: "Does the free dashboard update automatically?",
        answer:
          "No. The free dashboard shows the data in the file you sent. A dashboard that updates on its own, connected to Excel, Power BI or your systems, is a separate service we can quote if you need it.",
      },
      {
        question: "What tool and design do you deliver it in?",
        answer:
          "You choose: Power BI, Excel, Looker Studio or PDF, in your brand colors or a style you like if you want. If you don't mind, we pick whatever shows your data best. You don't need to pay for licenses to view it.",
      },
      {
        question: "What happens to my file afterwards?",
        answer:
          "We use it only for your dashboard, don't share it, and delete it within 30 days after delivery. If you want it deleted sooner, email contact@shinetechdata.com.",
      },
    ],
    guide: [
      "Rather build it yourself? Read how to ",
      "build an Excel dashboard that updates automatically",
      ".",
    ],
  },
};

import { setRequestLocale, getTranslations } from "next-intl/server";
import type { Metadata } from "next";
import { Check, X } from "lucide-react";
import { SITE_URL } from "@/lib/site";
import { languageAlternates } from "@/lib/seo/alternates";
import { Link } from "@/lib/i18n/navigation";
import { BreadcrumbJsonLd } from "@/components/seo/BreadcrumbJsonLd";
import { FaqJsonLd } from "@/components/landing/LandingJsonLd";
import { landingLocaleTags } from "@/lib/data/landings";
import { FreeDashboardForm, type FreeDashboardLocale } from "@/components/free-dashboard/FreeDashboardForm";
import { freeDashboardContent } from "@/components/free-dashboard/content";

const PATH = "/free-dashboard/";
const FORM_ID = "solicitar";
const TERMS_ID = "condiciones";

const contentFor = (locale: string) => freeDashboardContent[(locale === "en" ? "en" : "es") as FreeDashboardLocale];

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const c = contentFor(locale);
  const canonical = `${SITE_URL}/${locale}${PATH}`;
  const image = `${SITE_URL}/opengraph-image.png`;

  return {
    title: c.seoTitle,
    description: c.seoDescription,
    alternates: { canonical, languages: languageAlternates(PATH) },
    openGraph: {
      title: c.seoTitle,
      description: c.seoDescription,
      url: canonical,
      siteName: "ShineTechData",
      images: [{ url: image, width: 1200, height: 630 }],
      locale: locale === "es" ? "es_DO" : "en_US",
      type: "website",
    },
    twitter: { card: "summary_large_image", title: c.seoTitle, description: c.seoDescription, images: [image] },
  };
}

export default async function FreeDashboardPage({
  params,
}: {
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;
  setRequestLocale(locale);
  const lang: FreeDashboardLocale = locale === "en" ? "en" : "es";
  const c = freeDashboardContent[lang];
  const nav = await getTranslations({ locale, namespace: "nav" });

  return (
    <>
      <BreadcrumbJsonLd
        items={[
          { name: nav("home"), url: `${SITE_URL}/${locale}/` },
          { name: c.breadcrumb, url: `${SITE_URL}/${locale}${PATH}` },
        ]}
      />
      <FaqJsonLd faq={c.faq} inLanguage={landingLocaleTags[lang].lang} />

      <section className="relative overflow-hidden pt-15 pb-10">
        <div className="absolute inset-0 hero-glow -z-10" />
        <div className="mx-auto max-w-4xl px-4 sm:px-6 lg:px-8 text-center">
          <span className="inline-block rounded-full bg-primary/10 px-4 py-1.5 text-sm font-medium text-primary">
            {c.eyebrow}
          </span>
          <h1 className="mt-4 text-4xl font-extrabold tracking-tight sm:text-5xl">
            {c.title}
            <span className="gradient-text">{c.titleAccent}</span>
          </h1>
          <p className="mx-auto mt-5 max-w-2xl text-lg text-muted-foreground">{c.intro}</p>
          <a
            href={`#${FORM_ID}`}
            className="mt-8 inline-flex items-center justify-center rounded-full bg-linear-to-r from-primary to-accent px-7 py-3
              font-bold text-white shadow-lg shadow-primary/25 transition hover:brightness-110
              focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring"
          >
            {c.cta}
          </a>
        </div>
      </section>

      <div className="mx-auto max-w-4xl space-y-16 px-4 pb-20 sm:px-6 lg:px-8">
        <section aria-labelledby="steps-title">
          <h2 id="steps-title" className="text-2xl font-bold tracking-tight">
            {c.stepsTitle}
          </h2>
          <ol className="mt-6 grid gap-4 sm:grid-cols-3">
            {c.steps.map((step, i) => (
              <li key={step.title} className="rounded-2xl border border-border bg-card p-5">
                <span className="flex size-8 items-center justify-center rounded-full bg-primary/15 font-bold text-primary">
                  {i + 1}
                </span>
                <h3 className="mt-3 font-semibold">{step.title}</h3>
                <p className="mt-1 text-sm text-muted-foreground">{step.text}</p>
              </li>
            ))}
          </ol>
        </section>

        <div className="grid gap-6 md:grid-cols-2">
          <ScopeList title={c.includedTitle} items={c.included} included />
          <ScopeList title={c.excludedTitle} items={c.excluded} included={false} />
        </div>

        <section id={TERMS_ID} aria-labelledby="terms-title" className="scroll-mt-24 rounded-2xl border border-border bg-card p-6 sm:p-8">
          <h2 id="terms-title" className="text-2xl font-bold tracking-tight">
            {c.termsTitle}
          </h2>
          <p className="mt-2 text-muted-foreground">{c.termsIntro}</p>
          <ol className="mt-5 list-decimal space-y-3 pl-5 marker:font-semibold marker:text-primary">
            {c.terms.map((term) => (
              <li key={term} className="pl-1">
                {term}
              </li>
            ))}
          </ol>
          <p className="mt-6 text-sm text-muted-foreground">
            {c.termsFooter[0]}
            <Link href="/terms/" prefetch={false} className="text-primary underline underline-offset-4">
              {c.termsFooter[1]}
            </Link>
            {c.termsFooter[2]}
            <Link href="/privacy/" prefetch={false} className="text-primary underline underline-offset-4">
              {c.termsFooter[3]}
            </Link>
            {c.termsFooter[4]} {c.updated}.
          </p>
        </section>

        <div id={FORM_ID} className="scroll-mt-24">
          <FreeDashboardForm lang={lang} termsHref={`#${TERMS_ID}`} />
        </div>

        <section aria-labelledby="faq-title">
          <h2 id="faq-title" className="text-2xl font-bold tracking-tight">
            {c.faqTitle}
          </h2>
          <div className="mt-6 flex flex-col gap-4">
            {c.faq.map((item) => (
              <details key={item.question} className="group rounded-xl border border-border bg-card">
                <summary
                  className="flex cursor-pointer list-none items-center justify-between gap-4 rounded-lg px-6 py-5 font-bold
                    focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring"
                >
                  {item.question}
                  <span aria-hidden="true" className="text-xl leading-none text-primary transition-transform group-open:rotate-45">
                    +
                  </span>
                </summary>
                <p className="px-6 pb-5 text-muted-foreground">{item.answer}</p>
              </details>
            ))}
          </div>
          <p className="mt-6 text-muted-foreground">
            {c.guide[0]}
            <Link
              href="/blog/excel-dashboard-auto-refresh-power-bi/"
              prefetch={false}
              className="text-primary underline underline-offset-4"
            >
              {c.guide[1]}
            </Link>
            {c.guide[2]}
          </p>
        </section>
      </div>
    </>
  );
}

function ScopeList({ title, items, included }: { title: string; items: string[]; included: boolean }) {
  const Icon = included ? Check : X;
  return (
    <section className="rounded-2xl border border-border bg-card p-6">
      <h2 className="text-xl font-bold tracking-tight">{title}</h2>
      <ul className="mt-4 space-y-3">
        {items.map((item) => (
          <li key={item} className="flex gap-3">
            <Icon
              className={`mt-0.5 size-5 shrink-0 ${included ? "text-primary" : "text-muted-foreground"}`}
              aria-hidden="true"
            />
            <span>{item}</span>
          </li>
        ))}
      </ul>
    </section>
  );
}

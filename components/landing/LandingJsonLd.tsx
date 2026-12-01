import { JsonLd } from "@/components/JsonLd";
import { BreadcrumbJsonLd } from "@/components/seo/BreadcrumbJsonLd";
import { landingLocaleTags, landingUi, landingPath, type Landing, type LandingFaq } from "@/lib/data/landings";
import { ORG_ID, SITE_URL } from "@/lib/site";
import type { Service } from "@/lib/seo/types";

/** Absolute canonical URL of a landing (in its own locale, trailing slash). */
export function landingUrl(landing: Landing): string {
  return `${SITE_URL}/${landing.locale}${landingPath(landing.slug)}`;
}

// FAQPage is not part of the shared lib/seo/types union, so it is typed
// locally and rendered with the same escaping as <JsonLd>.
export interface FaqPageSchema {
  "@context": "https://schema.org";
  "@type": "FAQPage";
  inLanguage: string;
  mainEntity: {
    "@type": "Question";
    name: string;
    acceptedAnswer: { "@type": "Answer"; text: string };
  }[];
}

/** FAQPage for a list of visible questions; `inLanguage` is a BCP 47 tag such as `es-DO`. */
export function buildFaqSchema(faq: LandingFaq[], inLanguage: string): FaqPageSchema {
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    inLanguage,
    mainEntity: faq.map((item) => ({
      "@type": "Question",
      name: item.question,
      acceptedAnswer: { "@type": "Answer", text: item.answer },
    })),
  };
}

export function buildServiceSchema(landing: Landing): Service {
  return {
    "@type": "Service",
    name: landing.serviceName,
    description: landing.seoDescription,
    url: landingUrl(landing),
    serviceType: landing.serviceName,
    areaServed: landing.areaServed,
    inLanguage: landingLocaleTags[landing.locale].lang,
    provider: { "@id": ORG_ID },
  };
}

export function LandingJsonLd({ landing }: { landing: Landing }) {
  const url = landingUrl(landing);
  return (
    <>
      <BreadcrumbJsonLd
        items={[
          { name: landingUi[landing.locale].home, url: `${SITE_URL}/${landing.locale}/` },
          { name: landing.breadcrumbName, url },
        ]}
      />
      <JsonLd<Service> data={buildServiceSchema(landing)} />
      <FaqJsonLd faq={landing.faq} inLanguage={landingLocaleTags[landing.locale].lang} />
    </>
  );
}

/** Renders a FAQPage with the same escaping as <JsonLd>. */
export function FaqJsonLd({ faq, inLanguage }: { faq: LandingFaq[]; inLanguage: string }) {
  return (
    <script
      data-testid="json-ld"
      type="application/ld+json"
      dangerouslySetInnerHTML={{
        __html: JSON.stringify(buildFaqSchema(faq, inLanguage)).replace(/</g, "\\u003c"),
      }}
    />
  );
}

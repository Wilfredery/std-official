import { Link } from "@/lib/i18n/navigation";
import { useLocale, useTranslations } from "next-intl";
import { Phone, Mail, MapPin } from "lucide-react";
import { services } from "@/lib/data/services";
import { landingFooterLinks } from "@/lib/data/landings";
import { FooterLogo } from "./FooterLogo";

const footerLinks = [
  { href: "/", labelKey: "home" as const },
  { href: "/about/", labelKey: "about" as const },
  { href: "/services/", labelKey: "services" as const },
  { href: "/blog/", labelKey: "blog" as const },
  { href: "/contact/", labelKey: "contact" as const },
];

// Directories that list the site. Several require a link back as a condition of
// the listing, so keep these followed (no rel="nofollow"). Plain text links,
// not badge images: the CSP only allows same-origin images.
const featuredOn = [
  { name: "Twelve Tools", href: "https://twelve.tools" },
  { name: "Launchtory", href: "https://launchtory.com" },
  { name: "ShowMySites", href: "https://www.showmysites.com" },
];

export function Footer() {
  const t = useTranslations("footer");
  const navT = useTranslations("nav");
  const detailT = useTranslations("serviceDetail");
  const locale = useLocale();
  const year = new Date().getFullYear();
  // Each landing exists in one locale and is linked from that locale's footer only.
  const landingLinks = landingFooterLinks(locale);

  return (
    <footer className="border-t border-border mt-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-2 py-6">
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-8">
          {/* Brand */}
          <div className="sm:col-span-2">
            <Link
              href="/"
              prefetch={false}
              className="flex items-center gap-2 mb-4"
            >
              <FooterLogo />
              <span className="font-bold text-lg tracking-tight">
                <span className="gradient-text">Shine</span>
                TechData
              </span>
            </Link>
            <p className="text-sm text-muted-foreground max-w-xs leading-relaxed">
              {t("tagline")}
            </p>
            <p className="flex items-center gap-1.5 mt-3 text-sm text-muted-foreground">
              <MapPin className="size-4 shrink-0" aria-hidden="true" />
              {t("location")}
            </p>

            <div className="flex items-center gap-4 mt-4">
              <a
                href="tel:+18295849184"
                className="flex items-center gap-1.5 text-sm text-muted-foreground hover:text-primary
                transition-colors min-h-11"
                aria-label={t("callAria")}
              >
                <Phone className="size-4" /> 829-584-9184
              </a>

              <a
                href="mailto:contact@shinetechdata.com"
                className="flex items-center gap-1.5 text-sm text-muted-foreground hover:text-primary
                transition-colors min-h-11"
                aria-label={t("emailAria")}
              >
                <Mail className="size-4" />
                contact@shinetechdata.com
              </a>
            </div>
          </div>

          {/* Services */}
          <div>
            <h3 className="font-semibold text-sm mb-4">{t("services")}</h3>
            <ul>
              {services.map((s) => (
                <li key={s.slug}>
                  <Link
                    href={`/services/${s.slug}`}
                    prefetch={false}
                    className="text-sm text-muted-foreground hover:text-primary transition-colors
                        min-h-11 flex items-center"
                  >
                    {detailT(`services.${s.slug}.title`)}
                  </Link>
                </li>
              ))}
              {landingLinks.map(({ href, label }) => (
                <li key={href}>
                  <Link
                    href={href}
                    prefetch={false}
                    className="text-sm text-muted-foreground hover:text-primary transition-colors
                        min-h-11 flex items-center"
                  >
                    {label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Company */}
          <div>
            <h3 className="font-semibold text-sm mb-4">{t("company")}</h3>
            <ul>
              {footerLinks.map(({ href, labelKey }) => (
                <li key={href}>
                  <Link
                    href={href}
                    prefetch={false}
                    className="text-sm text-muted-foreground hover:text-primary transition-colors
                        min-h-11 flex items-center"
                  >
                    {navT(labelKey)}
                  </Link>
                </li>
              ))}

              <li>
                <Link
                  href="/privacy"
                  prefetch={false}
                  className="text-sm text-muted-foreground hover:text-primary transition-colors
                    min-h-11 flex items-center"
                >
                  {t("links.privacy")}
                </Link>
              </li>

              <li>
                <Link
                  href="/terms"
                  prefetch={false}
                  className="text-sm text-muted-foreground hover:text-primary transition-colors 
                    min-h-11 flex items-center"
                >
                  {t("links.terms")}
                </Link>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-8 flex flex-wrap items-center gap-x-4 gap-y-1 text-xs text-muted-foreground">
          <span>{t("featuredOn")}</span>
          {featuredOn.map(({ name, href }) => (
            <a
              key={href}
              href={href}
              target="_blank"
              rel="noopener"
              className="hover:text-primary hover:underline transition-colors min-h-11 flex items-center"
            >
              {name}
            </a>
          ))}
        </div>

        <div
          className="border-t border-border mt-4 pt-6 flex flex-col sm:flex-row items-center
        justify-between gap-3"
        >
          <p className="text-xs text-muted-foreground">
            © {year} ShineTechData. {t("rights")}
          </p>

          <a
            href={t("dev.linkedin")}
            target="_blank"
            rel="nofollow noopener noreferrer"
            className="text-ms gradient-text text-muted-foreground hover:text-primary hover:underline 
            transition-colors flex items-center gap-1 sm:ml-4"
          >
            {t("dev.text")}
          </a>
        </div>
      </div>
    </footer>
  );
}

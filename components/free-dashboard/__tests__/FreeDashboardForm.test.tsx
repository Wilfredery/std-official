import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { FreeDashboardForm } from "../FreeDashboardForm";

vi.mock("@/lib/i18n/navigation", () => ({
  Link: ({ href, children }: { href: string; children: React.ReactNode }) => <a href={href}>{children}</a>,
}));

describe("FreeDashboardForm", () => {
  const fetchMock = vi.fn();

  beforeEach(() => {
    fetchMock.mockReset().mockResolvedValue(new Response(JSON.stringify({ ok: true }), { status: 200 }));
    vi.stubGlobal("fetch", fetchMock);
  });
  afterEach(() => vi.unstubAllGlobals());

  async function fill(email: string, company = "Ferretería El Sol", acceptTerms = true) {
    const user = userEvent.setup();
    render(<FreeDashboardForm lang="es" termsHref="#condiciones" />);
    await user.type(screen.getByLabelText("Nombre"), "Ana Pérez");
    if (company) await user.type(screen.getByLabelText("Empresa"), company);
    await user.type(screen.getByLabelText("Correo de tu empresa"), email);
    await user.upload(screen.getByLabelText("Archivo de datos"), new File(["product,revenue\n"], "ventas.csv"));
    await user.selectOptions(screen.getByLabelText(/formato y diseño/i), "Looker Studio (Google)");
    await user.type(screen.getByLabelText(/qué te gustaría ver/i), "Ventas por mes");
    if (acceptTerms) await user.click(screen.getByRole("checkbox", { name: /acepto las condiciones/i }));
    await user.click(screen.getByRole("button", { name: "Enviar mis datos" }));
  }

  it("blocks free email providers before sending anything", async () => {
    await fill("ana@gmail.com");
    expect(screen.getByRole("alert")).toHaveTextContent(/correo de tu empresa/);
    expect(screen.getByLabelText("Correo de tu empresa")).toHaveAttribute("aria-invalid", "true");
    expect(screen.getByLabelText("Correo de tu empresa")).toHaveFocus();
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it("requires the company name", async () => {
    await fill("ana@ferreteriaelsol.com", "");
    expect(screen.getByRole("alert")).toHaveTextContent("Escribe el nombre de tu empresa.");
    expect(screen.getByLabelText("Empresa")).toHaveFocus();
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it("requires accepting the conditions", async () => {
    await fill("ana@ferreteriaelsol.com", "Ferretería El Sol", false);
    expect(screen.getByRole("alert")).toHaveTextContent("acepta las condiciones");
    expect(screen.getByRole("checkbox", { name: /acepto las condiciones/i })).toHaveFocus();
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it("links the conditions on the page", () => {
    render(<FreeDashboardForm lang="es" termsHref="#condiciones" />);
    expect(screen.getByRole("link", { name: "condiciones del dashboard gratis" })).toHaveAttribute("href", "#condiciones");
  });

  it("sends the form with its language and thanks the reader", async () => {
    await fill("ana@ferreteriaelsol.com");
    expect(fetchMock).toHaveBeenCalledWith("/api/analysis-request/", expect.objectContaining({ method: "POST" }));
    const body = fetchMock.mock.calls[0][1].body as FormData;
    expect(body.get("lang")).toBe("es");
    expect(body.get("email")).toBe("ana@ferreteriaelsol.com");
    expect(body.get("terms")).toBe("accepted");
    expect(body.get("goal")).toBe("Ventas por mes");
    expect(body.get("format")).toBe("looker_studio");
    expect(await screen.findByRole("status")).toHaveTextContent("ana@ferreteriaelsol.com");
  });

  it("shows the server's reason when it rejects the request", async () => {
    fetchMock.mockResolvedValueOnce(new Response(JSON.stringify({ error: "file_type" }), { status: 400 }));
    await fill("ana@ferreteriaelsol.com");
    expect(await screen.findByText(/debe ser Excel/)).toBeInTheDocument();
  });
});

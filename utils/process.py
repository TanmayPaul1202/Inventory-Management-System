from io import BytesIO
from django.http import HttpResponse
from django.template.loader import get_template

try:
    from xhtml2pdf import pisa
except ModuleNotFoundError as exc:
    pisa = None
    _xhtml2pdf_import_error = exc
else:
    _xhtml2pdf_import_error = None


# defining the function to convert an HTML file to a PDF file
def html_to_pdf(template_src, context_dict=None):
    if pisa is None:
        raise RuntimeError(
            "xhtml2pdf is required to generate PDFs. Install it with "
            "`pip install xhtml2pdf`."
        ) from _xhtml2pdf_import_error
    context_dict = context_dict or {}
    template = get_template(template_src)
    html = template.render(context_dict)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)
    if not pdf.err:
        return HttpResponse(result.getvalue(), content_type='application/pdf')
    return None

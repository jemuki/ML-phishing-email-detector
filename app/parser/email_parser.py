
import mailparser
from bs4 import BeautifulSoup


class EmailParser:

    def parse(self, filepath):

        mail = mailparser.parse_from_file(filepath)

        body = mail.body

        if mail.text_html:
            soup = BeautifulSoup(
                mail.text_html[0],
                "html.parser"
            )

            html_text = soup.get_text(" ")

        else:
            html_text = ""

        return {
            "from": mail.from_,
            "to": mail.to,
            "subject": mail.subject,
            "date": mail.date,
            "body": body,
            "html_text": html_text,
            "headers": mail.headers,
            "attachments": mail.attachments
        }
import os
from django.utils.text import slugify as orig_slugify
from base64 import b64encode


def slugify(txt: str, separator: str = '-') -> str:
    """
    :param txt:
    :param separator:
    :return:
    Built in django slugify function has problems with polish letter ł/Ł. So it fixes that problem
    """
    txt = str(txt)
    result = txt.replace("ł", "l").replace("Ł", "l").replace("/", "-").replace("\\", "-")
    result = orig_slugify(result, allow_unicode=False)
    result = result.replace('-', separator)
    return result


def file_parts(filename: str) -> tuple[str, str]:
    """
    :param filename:
    :return: tuple (slugified base part of filename, file extension)
    This is used as base function for create path of uploaded files stored in models
    """
    fnm = os.path.basename(filename)
    base, ext = os.path.splitext(fnm)
    return slugify(base), ext


def get_title_description_by_docstring(doc: str):
    docs = doc.strip().replace('\r\n', '\n').split('\n')
    title = docs[0] if len(docs) == 1 and len(docs[0]) < 255 else ''
    description = ''
    if len(docs) > 1:
        if len(docs) > 2 and not docs[1].strip():
            title = docs[0]
            description = '\n'.join([itm.strip() for itm in docs[2:]])
        else:
            description = '\n'.join(docs)
    return title, description


def cut_text(txt, limit):
    txt = txt or ''
    res = txt[:limit]
    postfix = '...' if res != txt else ''
    return res + postfix


def encode_file_to_base64(file_path: str) -> str:
    """Encode file to base64 string"""
    with open(file_path, 'rb') as f:
        encoded_bytes = b64encode(f.read())
        encoded_str = encoded_bytes.decode('utf-8')
    return encoded_str


def convert_file_to_data_uri(file_path: str, mime_type: str) -> str:
    """Convert file to data URI"""
    base64_str = encode_file_to_base64(file_path)
    data_uri = f'data:{mime_type};base64,{base64_str}'
    return data_uri


def convert_ttf_to_data_uri(font_path: str) -> str:
    """Convert TTF font file to data URI"""
    return convert_file_to_data_uri(font_path, 'font/ttf')

def create_html_tag(tag, **attributes):
    result=f"<{tag}"
    for key,value in attributes.items():
        result+=f" {key}='{value}'"
    result+=">"
    print(result)
create_html_tag('a',href='https://python.org',target='_blank')
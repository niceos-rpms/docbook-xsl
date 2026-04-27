Name:           docbook-xsl
Version:        1.79.2
Release:        1%{?dist}
Summary:        XSL stylesheets for transforming DocBook XML documents into various formats
Summary(ru):    Набор стилей XSL для преобразования XML-документов DocBook в различные форматы
License:        MIT
URL:            https://www.docbook.org
Source0:        https://github.com/docbook/xslt10-stylesheets/releases/download/release/%{version}/docbook-xsl-nons-%{version}.tar.bz2
Patch0:         https://www.linuxfromscratch.org/patches/blfs/12.2/docbook-xsl-nons-1.79.2-stack_fix-1.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

Provides:       docbook-style-xsl
Requires:       libxml2

BuildRequires:  zip

%description
DocBook XSL Stylesheets is a collection of XSLT stylesheets used to transform
DocBook XML documents into various output formats such as HTML, XHTML, manpages,
and XSL-FO (for PDF generation). The package provides the "no-namespace" variant
of the stylesheets.

%description -l ru
DocBook XSL Stylesheets — коллекция XSLT-стилей для преобразования документов
DocBook XML в различные выходные форматы (HTML, XHTML, manpages, XSL-FO для
генерации PDF и др.). Пакет предоставляет вариант стилей без namespace
("no-namespace").

%prep
%setup -q -n docbook-xsl-nons-%{version}

# RU: Макрос %patch использует fuzz=0 и может завершаться ошибкой; применяем патч вручную.
# EN: The %patch macro uses fuzz=0 and may fail; apply the patch manually.
patch -Np1 -i %{PATCH0}

%build
zip -d tools/lib/jython.jar Lib/distutils/command/wininst-6.exe
zip -d tools/lib/jython.jar Lib/distutils/command/wininst-7.1.exe

%install
install -v -m 0755 -d %{buildroot}%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}

cp -v -R \
    VERSION common eclipse epub extensions fo highlighting html \
    htmlhelp images javahelp lib manpages params profiling \
    roundtrip slides template tests tools webhelp website \
    xhtml xhtml-1_1 \
    %{buildroot}%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}

pushd %{buildroot}%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}
rm -f \
    extensions/saxon65.jar \
    tools/lib/saxon.jar \
    tools/lib/saxon9-ant.jar \
    tools/lib/saxon9he.jar
ln -s VERSION VERSION.xsl
popd

install -v -m 0644 -D README \
    %{buildroot}%{_docdir}/%{name}-%{version}/README.txt

install -v -m 0644 RELEASE-NOTES* NEWS* \
    %{buildroot}%{_docdir}/%{name}-%{version}

%post
if [ ! -d %{_sysconfdir}/xml ]; then
    install -v -m 0755 -d %{_sysconfdir}/xml
fi
if [ ! -f %{_sysconfdir}/xml/catalog ]; then
    xmlcatalog --noout --create %{_sysconfdir}/xml/catalog
fi

xmlcatalog --noout --add "rewriteSystem" \
    "http://cdn.docbook.org/release/xsl-nons/%{version}" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteSystem" \
    "https://cdn.docbook.org/release/xsl-nons/%{version}" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteURI" \
    "http://cdn.docbook.org/release/xsl-nons/%{version}" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteURI" \
    "https://cdn.docbook.org/release/xsl-nons/%{version}" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteSystem" \
    "http://cdn.docbook.org/release/xsl-nons/current" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteSystem" \
    "https://cdn.docbook.org/release/xsl-nons/current" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteURI" \
    "http://cdn.docbook.org/release/xsl-nons/current" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteURI" \
    "https://cdn.docbook.org/release/xsl-nons/current" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteSystem" \
    "http://docbook.sourceforge.net/release/xsl/current" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog &&

xmlcatalog --noout --add "rewriteURI" \
    "http://docbook.sourceforge.net/release/xsl/current" \
    "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
    %{_sysconfdir}/xml/catalog

%postun
if [ $1 -eq 0 ]; then
    if [ -f %{_sysconfdir}/xml/catalog ]; then
        xmlcatalog --noout --del \
            "%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}" \
            %{_sysconfdir}/xml/catalog
    fi
fi

%files
%defattr(-,root,root,-)
%{_datadir}/xml/docbook/xsl-stylesheets-nons-%{version}
%{_docdir}/%{name}-%{version}

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.79.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

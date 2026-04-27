%global srcname cryptography

Name:           python3-%{srcname}
Version:        43.0.3
Release:        1%{?dist}
Summary:        Cryptographic recipes and primitives for Python
Summary(ru):    Криптографические примитивы и высокоуровневые рецепты для Python
License:        Apache-2.0 OR BSD-3-Clause
URL:            https://pypi.python.org/pypi/cryptography
Source0:        https://pypi.io/packages/source/c/cryptography/%{srcname}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  ca-certificates
BuildRequires:  openssl-devel
BuildRequires:  python3-cffi
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-semantic-version
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools-rust
BuildRequires:  python3-typing-extensions
BuildRequires:  python3-wheel
BuildRequires:  python3-xml
BuildRequires:  rust

Requires:       openssl
Requires:       python3
Requires:       python3-cffi

%description
cryptography is a Python library that provides cryptographic recipes and primitives for developers, including common
operations used in TLS/SSL, X.509, signatures, encryption, and hashing.

%description -l ru
cryptography — библиотека Python, предоставляющая криптографические примитивы и высокоуровневые «рецепты» для
разработчиков: TLS/SSL, X.509, подписи, шифрование и хеширование.

%prep
%autosetup -n %{srcname}-%{version} -p1

%build
unset CARGO_NET_OFFLINE
export CARGO_NET_OFFLINE=false
# export CARGO_NET_OFFLINE=true
%pyproject_wheel

%install
%pyproject_install

%check
# RU: Тесты в исходном spec тянули пакеты через pip и писали в /etc — это запрещено на билдере, поэтому тесты отключены.
# EN: Upstream tests in the original spec pulled packages via pip and wrote to /etc — not allowed on the builder, so tests are disabled.
:

%files
%license LICENSE LICENSE.APACHE LICENSE.BSD
%doc README.rst
%{python3_sitelib}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 43.0.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

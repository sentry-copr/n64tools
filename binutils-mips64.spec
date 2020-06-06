%global			cross mips64-elf

Name:			binutils-%{cross}
Version:		2.34
Release:        1%{?dist}
Summary:		mips gcc compiler

License:		GPLv3+ and GPLv3+ with exceptions and GPLv2+ with exceptions and LGPLv2+ and BSD
URL:			http://gcc.gnu.org
Source0:		ftp://ftp.gnu.org/gnu/binutils/binutils-%{version}.tar.bz2

BuildRequires: gcc
BuildRequires: texinfo >= 4.0
BuildRequires: /usr/bin/pod2man

%description
generic mips version of binutils

%prep
%autosetup -n binutils-%{version}

%build

%configure \
	--disable-silent-rules \
	--enable-checking \
	--program-prefix=$prefix \
	--disable-shared \
	--disable-install_libbfd \
	--enable-deterministic-archives=no \
	--enable-compressed-debug-sections=none \
	--enable-generate-build-notes=no \
	--enable-lto \
	--target=%{cross} --with-arch=vr4300 \
	--program-prefix=%{cross}- \
	--enable-64-bit-bfd \
	--enable-plugins

%make_build


%install
%make_install
rm -rf %{buildroot}%{_datadir}/locale %{buildroot}%{_infodir}

%files
%license COPYING
%{_bindir}/%{cross}-*
%dir %{_prefix}/%{cross}
%{_prefix}/%{cross}/bin
%{_prefix}/%{cross}/lib
%{_mandir}/man1/%{cross}-*.1.gz

%changelog
* Sat Jun 06 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 2.34-1
- Initial Release



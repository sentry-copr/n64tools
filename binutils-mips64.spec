%global         cross mips64-elf

Name:           binutils-%{cross}
Version:        2.37
Release:        1%{?dist}
Summary:        %{cross} binutils

License: GPLv3+
URL:            https://sourceware.org/binutils
Source:         https://ftp.gnu.org/gnu/binutils/binutils-%{version}.tar.xz

BuildRequires: gcc
BuildRequires: texinfo >= 4.0
BuildRequires: /usr/bin/pod2man

%description
%{cross} version of binutils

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
rm %{buildroot}%{_libdir}/bfd-plugins/libdep.a

%files
%license COPYING
%{_bindir}/%{cross}-*
%dir %{_prefix}/%{cross}
%{_prefix}/%{cross}/bin
%{_prefix}/%{cross}/lib
%{_mandir}/man1/%{cross}-*.1.gz

%changelog
* Fri Dec 31 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 2.37-1
- Update to 2.37

* Sat Jun 06 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 2.34-1
- Initial Release



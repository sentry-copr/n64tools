%global         cross mips64-elf

Name:           gcc-%{cross}
Version:        11.2.0
%global         cross_binutils_version 2.37
Release:        1%{?dist}
Summary:        %{cross} gcc

License:        GPLv3+ and GPLv3+ with exceptions and GPLv2+ with exceptions and LGPLv2+ and BSD
URL:            http://gcc.gnu.org
Source0:        https://ftp.gnu.org/gnu/gcc/gcc-%{version}/gcc-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gmp-devel
BuildRequires:  mpfr-devel
BuildRequires:  libmpc-devel
BuildRequires:  zlib-devel, gettext, dejagnu, bison, flex, texinfo, sharutils
BuildRequires:  binutils-%{cross} >= %{cross_binutils_version}
Requires:       binutils-%{cross} >= %{cross_binutils_version}

%description
%{cross} version of gcc


%prep
%autosetup -c

%package -n cpp-%{cross}
Summary: Cross-build binary utilities for %{cross}
Requires:       gcc-%{cross} == %{version}-%{release}
%description -n cpp-%{cross}
%{cross} version of cpp

%package -n gcc-c++-%{cross}
Summary: Cross-build binary utilities for %{cross}
Requires:       gcc-%{cross} == %{version}-%{release}
%description -n gcc-c++-%{cross}
%{cross} version of g++

%build

cd gcc-%{version}

CFLAGS_FOR_TARGET="-g -O2 -Wall -fexceptions" \
AR_FOR_TARGET=%{_bindir}/%{cross}-ar \
AS_FOR_TARGET=%{_bindir}/%{cross}-as \
LD_FOR_TARGET=%{_bindir}/%{cross}-ld \
NM_FOR_TARGET=%{_bindir}/%{cross}-nm \
OBJDUMP_FOR_TARGET=%{_bindir}/%{cross}-objdump \
RANLIB_FOR_TARGET=%{_bindir}/%{cross}-ranlib \
READELF_FOR_TARGET=%{_bindir}/%{cross}-readelf \
STRIP_FOR_TARGET=%{_bindir}/%{cross}-strip \
LDFLAGS='-Wl,-z,relro ' \
./configure \
    --datadir=%{_datadir} \
    --disable-decimal-float \
    --disable-dependency-tracking \
    --disable-gold \
    --disable-libgcj \
    --disable-libgomp \
    --disable-libmpx \
    --disable-libquadmath \
    --disable-libssp \
    --disable-libunwind-exceptions \
    --disable-shared \
    --disable-silent-rules \
    --disable-sjlj-exceptions \
    --disable-threads \
    --with-ld=/usr/bin/%{cross}-ld \
    --enable-__cxa_atexit \
    --enable-checking=release \
    --enable-gnu-unique-object \
    --enable-initfini-array \
    --enable-languages=c,c++ \
    --enable-linker-build-id \
    --enable-lto \
    --enable-nls \
    --enable-obsolete \
    --enable-plugin \
    --enable-targets=all \
    --exec-prefix=%{_exec_prefix} \
    --includedir=%{_includedir} \
    --infodir=%{_infodir} \
    --libexecdir=%{_libexecdir} \
    --localstatedir=%{_localstatedir} \
    --mandir=%{_mandir} \
    --prefix=%{_prefix} \
    --program-prefix=%{cross}- \
    --sbindir=%{_sbindir} \
    --sharedstatedir=%{_sharedstatedir} \
    --sysconfdir=%{_sysconfdir} \
    --target=%{cross} --with-arch=vr4300 \
    --with-gcc-major-version-only \
    --with-newlib \
    --with-plugin-ld=%{_bindir}/%{cross}-ld \
    --with-sysroot=%{_prefix}/%{cross}/sys-root \
    --with-system-libunwind \
    --with-system-zlib \
    --without-headers \
    --enable-gnu-indirect-function

cd ..

AR_FOR_TARGET=%{_bindir}/%{cross}-ar \
AS_FOR_TARGET=%{_bindir}/%{cross}-as \
LD_FOR_TARGET=%{_bindir}/%{cross}-ld \
NM_FOR_TARGET=%{_bindir}/%{cross}-nm \
OBJDUMP_FOR_TARGET=%{_bindir}/%{cross}-objdump \
RANLIB_FOR_TARGET=%{_bindir}/%{cross}-ranlib \
READELF_FOR_TARGET=%{_bindir}/%{cross}-readelf \
STRIP_FOR_TARGET=%{_bindir}/%{cross}-strip \
make -C gcc-%{version} %{_smp_mflags} tooldir=%{_prefix} all-gcc

%install
make -C gcc-%{version} DESTDIR=%{buildroot} install-gcc
rm -rf %{buildroot}%{_datadir}/locale %{buildroot}%{_infodir} %{buildroot}%{_mandir}/man7

%files
%license gcc-%{version}/COPYING
%{_bindir}/%{cross}-gcc*
%{_bindir}/%{cross}-gcov*
%{_bindir}/%{cross}-lto-dump
%{_prefix}/lib/gcc/%{cross}/11
%{_libexecdir}/gcc/%{cross}/11
%{_mandir}/man1/%{cross}-*.1.gz

%files -n gcc-c++-%{cross}
%{_bindir}/%{cross}-c++
%{_bindir}/%{cross}-g++

%files -n cpp-%{cross}
%{_bindir}/%{cross}-cpp

%changelog
* Fri Dec 31 2021 Jan Drögehoff <sentrycraft123@gmail.com> - 11.2.0-1
- Update to 11.2.0

* Sat Aug 22 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 10.2.1-1
- Update to 10.2.1

* Sat Jun 06 2020 Jan Drögehoff <sentrycraft123@gmail.com> - 10.1.0-1
- Initial Release



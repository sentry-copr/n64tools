%global         __strip /bin/true
%global         debug_package %{nil}
%global         cross mips64-elf

Name:           newlib-%{cross}
Version:        4.1.0
%global         cross_newlib_version 4.1.0
Release:        2%{?dist}
Summary:        %{cross} newlib

License:        BSD
URL:            http://gcc.gnu.org
Source0:        https://sourceware.org/pub/newlib/newlib-%{version}.tar.gz

BuildRequires:  binutils-%{cross}
BuildRequires:  gcc-%{cross}
BuildRequires:  gcc

%description
%{cross} version of newlib

%prep
%autosetup -c

%build

CFLAGS_FOR_TARGET="-DHAVE_ASSERT_FUNC -O2" \
./newlib-%{version}/configure \
    --target=%{cross} \
    --prefix="%{_prefix}" \
    --with-cpu=mips64vr4300 \
    --disable-threads \
    --disable-libssp \
    --disable-werror

%make_build

%install
%make_install
mkdir -p %{buildroot}%{_prefix}/%{cross}/sys-root/usr
mv %{buildroot}%{_prefix}/%{cross}/lib %{buildroot}%{_prefix}/%{cross}/sys-root/usr/lib
mv %{buildroot}%{_prefix}/%{cross}/include %{buildroot}%{_prefix}/%{cross}/sys-root/usr/include

%files
%license newlib-%{version}/COPYING
%{_prefix}/%{cross}/sys-root/usr/lib
%{_prefix}/%{cross}/sys-root/usr/include

%changelog
* Wed May 18 2022 Jan Drögehoff <sentrycraft123@gmail.com> - 4.1.0-2
- rebuild for updated gcc

* Sun Mar 27 2022 Jan Drögehoff <sentrycraft123@gmail.com> - 4.1.0-1
- Initial Release




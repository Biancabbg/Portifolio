
(function () {
    var elementoRaiz = document.documentElement,
        menuNavegacao = document.getElementById('menu-navegacao');

    document.getElementById('ano-atual').textContent = new Date().getFullYear();

    // Recupera o tema salvo
    try {
        var temaSalvo = localStorage.getItem('tema');

        if (temaSalvo) {
            elementoRaiz.setAttribute('data-theme', temaSalvo);
        }
    } catch (e) { }

    // Alterna entre tema claro e escuro
    document.getElementById('alternar-tema').onclick = function () {
        var temaEscuro = elementoRaiz.getAttribute('data-theme')
            ? elementoRaiz.getAttribute('data-theme') === 'dark'
            : matchMedia('(prefers-color-scheme:dark)').matches;

        var novoTema = temaEscuro ? 'light' : 'dark';

        elementoRaiz.setAttribute('data-theme', novoTema);

        try {
            localStorage.setItem('tema', novoTema);
        } catch (e) { }
    };

    // Abre e fecha o menu de navegação
    document.getElementById('alternar-menu').onclick = function () {
        menuNavegacao.classList.toggle('menu-aberto');
    };

    // Fecha o menu ao selecionar um link
    menuNavegacao.addEventListener('click', function (evento) {
        if (evento.target.classList.contains('link-navegacao')) {
            menuNavegacao.classList.remove('menu-aberto');
        }
    });

    // Anima os elementos quando aparecem na tela
    var observadorAnimacoes = new IntersectionObserver(
        function (elementos) {
            elementos.forEach(function (elemento) {
                if (elemento.isIntersecting) {
                    elemento.target.classList.add('visivel');
                    observadorAnimacoes.unobserve(elemento.target);
                }
            });
        },
        { threshold: .08 }
    );

    document.querySelectorAll('.animar-entrada').forEach(function (secao) {
        observadorAnimacoes.observe(secao);
    });

    // Identifica os links do menu de navegação
    var linksNavegacao = [].slice.call(
        document.querySelectorAll('nav a.link-navegacao')
    );

    // Destaca o link correspondente à seção visível
    var observadorSecoes = new IntersectionObserver(
        function (elementos) {
            elementos.forEach(function (elemento) {
                if (elemento.isIntersecting) {
                    linksNavegacao.forEach(function (link) {
                        link.classList.toggle(
                            'link-ativo',
                            link.getAttribute('href') === '#' + elemento.target.id
                        );
                    });
                }
            });
        },
        { rootMargin: '-40% 0px -55% 0px' }
    );

    document.querySelectorAll('main section').forEach(function (secao) {
        observadorSecoes.observe(secao);
    });
})();

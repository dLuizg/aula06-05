from repository.cinema_repository import CinemaRepository
from repository.filme_repository import FilmeRepository
from repository.sessao_repository import SessaoRepository
from repository.ingresso_repository import IngressoRepository
from service.cinema_service import CinemaService
from service.filme_service import FilmeService
from service.sessao_service import SessaoService
from service.ingresso_service import IngressoService
from controller.cinema_controller import CinemaController
from controller.filme_controller import FilmeController
from controller.sessao_controller import SessaoController
from controller.ingresso_controller import IngressoController
from view.cinema_view_web import CinemaViewWeb


def main():
    cinema_repo = CinemaRepository()
    filme_repo = FilmeRepository()
    sessao_repo = SessaoRepository()
    ingresso_repo = IngressoRepository()

    cinema_service = CinemaService(cinema_repo)
    filme_service = FilmeService(filme_repo)
    sessao_service = SessaoService(sessao_repo, cinema_repo, filme_repo)
    ingresso_service = IngressoService(ingresso_repo, sessao_repo, cinema_repo)

    cinema_ctrl = CinemaController(cinema_service)
    filme_ctrl = FilmeController(filme_service)
    sessao_ctrl = SessaoController(sessao_service)
    ingresso_ctrl = IngressoController(ingresso_service)

    view_web = CinemaViewWeb(cinema_ctrl, filme_ctrl, sessao_ctrl, ingresso_ctrl)
    view_web.run()


if __name__ == "__main__":
    main()

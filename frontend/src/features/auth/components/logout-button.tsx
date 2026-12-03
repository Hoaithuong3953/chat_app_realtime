import { Button } from '@mantine/core'
import { useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'

import { PATHS } from '@/app/routes/paths'
import {useLogout} from '@/features/auth/hooks'

export function LogoutButton() {
  const logout = useLogout()
  const navigate = useNavigate()
  const {t} = useTranslation('auth/logout')

  const handleLogout = () => {
    logout()
    navigate(PATHS.AUTH.LOGIN, {replace: true})
  }

  return (
    <Button onClick={handleLogout}>
      {t('submit')}
    </Button>
  )
}